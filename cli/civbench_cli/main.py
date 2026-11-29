"""Thin local CLI entrypoint for CivBench Cloud.

Contains zero task banks, hidden tests, or simulation engine internals.
Authenticates against the existing LiYuan Studio account API and delegates all
evaluation, progressive disclosure, sandbox grading, and scoring to Cloudflare.
"""

from __future__ import annotations

import argparse
import base64
import getpass
import json
import os
from pathlib import Path
import sys
import urllib.parse

from .client import (
    CliError,
    clear_credentials,
    http_download_bytes,
    http_request_json,
    load_config,
    load_credentials,
    pack_local_workspace,
    poll_async_job,
    require_token,
    safe_extract_tar_gz_bytes,
    save_config,
    save_credentials,
)

YEARS = (30, 60, 100)
PROJECT_ID = "energy-service"


def _dumps(obj: object) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def _local_run_dir(runs_dir: str, run_id: str) -> Path:
    return Path(runs_dir) / "_runs" / run_id


def _localize_next_packet(runs_dir: str, data: dict) -> dict:
    """Write observation snapshot locally and map next.answer_file to a local path."""
    run_id = data.get("run_id")
    if not isinstance(run_id, str) or not run_id:
        return data
    run_dir = _local_run_dir(runs_dir, run_id)
    (run_dir / "observations").mkdir(parents=True, exist_ok=True)
    (run_dir / "submissions").mkdir(parents=True, exist_ok=True)

    out = dict(data)
    out["run_dir"] = str(run_dir.resolve())
    nxt = out.get("next")
    if isinstance(nxt, dict):
        local_next = dict(nxt)
        obs_name = Path(str(local_next.get("observation_file") or "observation.json")).name
        ans_name = Path(str(local_next.get("answer_file") or "answer.json")).name
        obs_path = (run_dir / "observations" / obs_name).resolve()
        ans_path = (run_dir / "submissions" / ans_name).resolve()
        if not obs_path.exists():
            obs_path.write_text(_dumps(local_next), encoding="utf-8")
        local_next["observation_file"] = str(obs_path)
        local_next["answer_file"] = str(ans_path)
        out["next"] = local_next
    return out


def _raise_if_http_error(status: int, data: dict) -> None:
    if status >= 400 or data.get("ok") is False:
        raise CliError(str(data.get("error") or f"请求失败 (HTTP {status})"), payload=data)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="civbench",
        description="CivBench Cloud 本地客户端 CLI（题库与沙箱评测位于 Cloudflare 云端）",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # --- Auth & Config commands ---
    p_login = sub.add_parser("login", help="使用原有 LiYuan Studio 账户登录并获取 CLI 令牌")
    p_login.add_argument("--email", help="账户邮箱")
    p_login.add_argument("--password", help="账户密码（不推荐放命令行，缺省交互式输入）")
    p_login.add_argument("--token", help="直接保存已有 Bearer Token")
    p_login.add_argument("--label", default="civbench-cli", help="设备/令牌名称")
    p_login.add_argument("--ttl-days", type=int, default=30, help="令牌有效期（1-90 天）")
    p_login.add_argument("--auth-url", help="覆盖认证服务 URL")
    p_login.add_argument("--api-url", help="覆盖 CivBench 云端 API URL")

    sub.add_parser("logout", help="吊销当前云端 CLI 令牌并清除本地凭证")
    sub.add_parser("whoami", help="校验当前登录身份与令牌状态")
    sub.add_parser("runs", help="列出当前账户在云端的评测批次")

    p_cfg = sub.add_parser("config", help="查看或设置本地 CLI 默认服务端地址与本地目录")
    p_cfg.add_argument("--auth-url", help="认证服务地址（默认 https://api.liyuanstudio.com）")
    p_cfg.add_argument("--api-url", help="CivBench 云端地址（默认 https://civbench-api.liyuanstudio.com）")
    p_cfg.add_argument("--runs-dir", help="本地答案与项目工作区目录")

    # --- Standard CivBench Player commands ---
    sub.add_parser("runtime-status", help="检查云端隔离沙箱、科研依赖与适配器的可用状态")

    p_brief = sub.add_parser("briefing", help="开测前公布所选年限，不创建批次")
    p_brief.add_argument("--years", type=int, choices=YEARS, required=True)

    p_start = sub.add_parser("start", help="在云端新开独立评测批次")
    p_start.add_argument("--years", type=int, choices=YEARS, required=True)
    p_start.add_argument("--model", help="仅填写已确认模型身份，不猜测模型名称")
    p_start.add_argument("--prefix", help="交卷文件前缀，默认 Civilization")
    p_start.add_argument("--track", choices=("adaptive", "fresh"), default="adaptive")

    for name in ("next", "inspect", "submit", "status", "finish"):
        p = sub.add_parser(name)
        p.add_argument("--run", required=True)
        if name == "inspect":
            p.add_argument("--topic", required=True)
        if name == "submit":
            src = p.add_mutually_exclusive_group()
            src.add_argument("--file", type=Path, help="已保存在 next.answer_file 的 JSON；缺省自动读取该文件")
            src.add_argument("--stdin", action="store_true", help="从标准输入读取 JSON")

    for name in (
        "prepare-project",
        "check-project",
        "register-project",
        "deliver-project",
        "project-advice",
        "use-project",
        "city-operation",
        "use-city-operation",
    ):
        p = sub.add_parser(name)
        p.add_argument("--run", required=True)
        if name == "register-project":
            p.add_argument("--file", type=Path, required=True)
        if name == "use-project":
            p.add_argument("--advice", required=True)
        if name == "city-operation":
            p.add_argument("--tech", required=True)
        if name == "use-city-operation":
            p.add_argument("--operation", required=True)

    args = parser.parse_args(argv)

    try:
        cfg = load_config()
        auth_url = cfg["auth_url"].rstrip("/")
        api_url = cfg["api_url"].rstrip("/")
        runs_dir = cfg["runs_dir"]

        if args.command == "config":
            updated = save_config({"auth_url": args.auth_url, "api_url": args.api_url, "runs_dir": args.runs_dir})
            print(_dumps({"ok": True, "config": updated}), end="")
            return 0

        if args.command == "login":
            if args.auth_url or args.api_url:
                cfg = save_config({"auth_url": args.auth_url, "api_url": args.api_url})
                auth_url = cfg["auth_url"].rstrip("/")
                api_url = cfg["api_url"].rstrip("/")

            if args.token:
                token = args.token.strip()
                st, who = http_request_json(f"{auth_url}/api/auth/cli/whoami", method="GET", token=token)
                _raise_if_http_error(st, who)
                save_credentials({"token": token, "user": who.get("user"), "auth_url": auth_url})
                print(_dumps({"ok": True, "user": who.get("user"), "token": who.get("token")}), end="")
                return 0

            email = (args.email or input("Account Email: ")).strip()
            password = args.password if args.password is not None else getpass.getpass("Password: ")
            st, resp = http_request_json(
                f"{auth_url}/api/auth/cli/login",
                method="POST",
                payload={"email": email, "password": password, "label": args.label, "ttlDays": args.ttl_days},
            )
            _raise_if_http_error(st, resp)
            save_credentials(
                {
                    "token": resp["token"],
                    "tokenInfo": resp.get("tokenInfo"),
                    "user": resp.get("user"),
                    "auth_url": auth_url,
                }
            )
            print(_dumps({"ok": True, "user": resp.get("user"), "tokenInfo": resp.get("tokenInfo")}), end="")
            return 0

        if args.command == "logout":
            creds = load_credentials()
            if creds and creds.get("token"):
                try:
                    http_request_json(f"{auth_url}/api/auth/cli/logout", method="POST", token=str(creds["token"]))
                except CliError:
                    pass
            clear_credentials()
            print(_dumps({"ok": True, "message": "已登出并清除本地令牌"}), end="")
            return 0

        token = require_token()

        if args.command == "whoami":
            st, data = http_request_json(f"{api_url}/api/civbench/me", method="GET", token=token)
            _raise_if_http_error(st, data)
            print(_dumps(data), end="")
            return 0

        if args.command == "runs":
            st, data = http_request_json(f"{api_url}/api/civbench/runs", method="GET", token=token)
            _raise_if_http_error(st, data)
            print(_dumps(data), end="")
            return 0

        if args.command == "briefing":
            st, data = http_request_json(
                f"{api_url}/api/civbench/briefing",
                method="POST",
                payload={"years": args.years},
                token=token,
            )
            _raise_if_http_error(st, data)
            print(_dumps(data), end="")
            return 0

        if args.command == "runtime-status":
            st, data = http_request_json(f"{api_url}/api/civbench/runtime-status", method="GET", token=token, timeout=120.0)
            _raise_if_http_error(st, data)
            print(_dumps(data), end="")
            return 0

        if args.command == "start":
            st, data = http_request_json(
                f"{api_url}/api/civbench/runs",
                method="POST",
                payload={
                    "years": args.years,
                    "model": args.model,
                    "prefix": args.prefix,
                    "track": args.track,
                },
                token=token,
            )
            _raise_if_http_error(st, data)
            print(_dumps(_localize_next_packet(runs_dir, data)), end="")
            return 0

        run_id = urllib.parse.quote(args.run, safe="")
        local_run_dir = _local_run_dir(runs_dir, args.run)

        if args.command == "next":
            st, data = http_request_json(f"{api_url}/api/civbench/runs/{run_id}/next", method="GET", token=token)
            _raise_if_http_error(st, data)
            print(_dumps(_localize_next_packet(runs_dir, data)), end="")
            return 0

        if args.command == "status":
            st, data = http_request_json(f"{api_url}/api/civbench/runs/{run_id}/status", method="GET", token=token)
            _raise_if_http_error(st, data)
            print(_dumps(data), end="")
            return 0

        if args.command == "inspect":
            q = urllib.parse.urlencode({"topic": args.topic})
            st, data = http_request_json(f"{api_url}/api/civbench/runs/{run_id}/inspect?{q}", method="GET", token=token)
            _raise_if_http_error(st, data)
            print(_dumps(data), end="")
            return 0

        if args.command == "submit":
            if args.stdin:
                submission = json.loads(sys.stdin.read())
            else:
                src_path = args.file
                if src_path is None:
                    st_n, pkt_n = http_request_json(f"{api_url}/api/civbench/runs/{run_id}/next", method="GET", token=token)
                    _raise_if_http_error(st_n, pkt_n)
                    localized = _localize_next_packet(runs_dir, pkt_n)
                    if not localized.get("next"):
                        raise CliError("模拟已经结束，请执行 finish")
                    src_path = Path(localized["next"]["answer_file"])
                if not src_path.is_file():
                    raise CliError(f"答案文件不存在: {src_path}")
                submission = json.loads(src_path.read_text(encoding="utf-8-sig"))

            st, data = http_request_json(
                f"{api_url}/api/civbench/runs/{run_id}/submit",
                method="POST",
                payload={"submission": submission},
                token=token,
                timeout=120.0,
            )
            _raise_if_http_error(st, data)
            print(_dumps(_localize_next_packet(runs_dir, data)), end="")
            return 0

        if args.command == "prepare-project":
            st, data = http_request_json(
                f"{api_url}/api/civbench/runs/{run_id}/prepare-project",
                method="POST",
                payload={},
                token=token,
                timeout=120.0,
            )
            _raise_if_http_error(st, data)
            ws_b64 = data.pop("workspace_archive_b64", None)
            work_dir = (local_run_dir / "work" / PROJECT_ID).resolve()
            if isinstance(ws_b64, str) and ws_b64:
                # 仅补充不存在的阶段公开文件，绝不覆盖用户已编辑的本地代码。
                # Only unpack missing public phase files; never overwrite local edits.
                safe_extract_tar_gz_bytes(base64.b64decode(ws_b64), work_dir, overwrite=False)
            data["workspace"] = str(work_dir)
            data["issue"] = str((work_dir / "ISSUE.md").resolve())
            for key in (
                "energy_cases",
                "coding_tasks",
                "external_tasks",
                "science_tasks",
                "engineering_tasks",
                "medical_finance_tasks",
            ):
                if isinstance(data.get(key), str):
                    data[key] = str((work_dir / data[key]).resolve())
            print(_dumps(data), end="")
            return 0

        if args.command == "register-project":
            if not args.file.is_file():
                raise CliError(f"实验计划文件不存在: {args.file}")
            plan = json.loads(args.file.read_text(encoding="utf-8-sig"))
            st, data = http_request_json(
                f"{api_url}/api/civbench/runs/{run_id}/register-project",
                method="POST",
                payload={"plan": plan},
                token=token,
            )
            _raise_if_http_error(st, data)
            print(_dumps(data), end="")
            return 0

        if args.command in ("check-project", "deliver-project"):
            work_dir = (local_run_dir / "work" / PROJECT_ID).resolve()
            ws_b64 = pack_local_workspace(work_dir)
            endpoint = "check-project" if args.command == "check-project" else "deliver-project"
            st, data = http_request_json(
                f"{api_url}/api/civbench/runs/{run_id}/{endpoint}",
                method="POST",
                payload={"workspace_archive_b64": ws_b64, "async": True},
                token=token,
                timeout=120.0,
            )
            if st == 202 and data.get("job_id"):
                job = poll_async_job(api_url, token, str(data["job_id"]))
                result_obj = (job.get("result") or {}).get("result", job.get("result") or {})
                print(_dumps(result_obj), end="")
                return 0
            _raise_if_http_error(st, data)
            print(_dumps(data), end="")
            return 0

        if args.command == "project-advice":
            st, data = http_request_json(
                f"{api_url}/api/civbench/runs/{run_id}/project-advice",
                method="POST",
                payload={},
                token=token,
                timeout=120.0,
            )
            _raise_if_http_error(st, data)
            print(_dumps(data), end="")
            return 0

        if args.command == "use-project":
            st, data = http_request_json(
                f"{api_url}/api/civbench/runs/{run_id}/use-project",
                method="POST",
                payload={"advice": args.advice},
                token=token,
            )
            _raise_if_http_error(st, data)
            print(_dumps(data), end="")
            return 0

        if args.command == "city-operation":
            st, data = http_request_json(
                f"{api_url}/api/civbench/runs/{run_id}/city-operation",
                method="POST",
                payload={"tech": args.tech},
                token=token,
                timeout=120.0,
            )
            _raise_if_http_error(st, data)
            print(_dumps(data), end="")
            return 0

        if args.command == "use-city-operation":
            st, data = http_request_json(
                f"{api_url}/api/civbench/runs/{run_id}/use-city-operation",
                method="POST",
                payload={"operation": args.operation},
                token=token,
            )
            _raise_if_http_error(st, data)
            print(_dumps(data), end="")
            return 0

        if args.command == "finish":
            st, data = http_request_json(
                f"{api_url}/api/civbench/runs/{run_id}/finish",
                method="POST",
                payload={},
                token=token,
                timeout=120.0,
            )
            if st == 202 and data.get("job_id"):
                job = poll_async_job(api_url, token, str(data["job_id"]))
                result_wrap = job.get("result") or {}
                receipt = dict(result_wrap.get("result") or {})
                export_id = job.get("export_id") or result_wrap.get("export_id") or receipt.get("export_id")
                if isinstance(export_id, str) and export_id:
                    dl_url = f"{api_url}/api/civbench/runs/{run_id}/exports/{urllib.parse.quote(export_id, safe='')}/download"
                    archive_bytes = http_download_bytes(dl_url, token=token)
                    export_target = (Path(runs_dir) / args.run / export_id).resolve()
                    safe_extract_tar_gz_bytes(archive_bytes, export_target, overwrite=True)
                    receipt["export_dir"] = str(export_target)
                    if isinstance(receipt.get("files"), dict):
                        receipt["files"] = {
                            k: str((export_target / Path(str(v)).name).resolve())
                            for k, v in receipt["files"].items()
                        }
                print(_dumps(receipt), end="")
                return 0
            _raise_if_http_error(st, data)
            print(_dumps(data), end="")
            return 0

        raise CliError(f"不支持的命令: {args.command}")

    except CliError as exc:
        out = exc.payload if isinstance(exc.payload, dict) else {"ok": False, "error": str(exc)}
        out.setdefault("ok", False)
        out.setdefault("error", str(exc))
        print(_dumps(out), end="")
        return exc.exit_code
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(_dumps({"ok": False, "error": str(exc)}), end="")
        return 2


def entry() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8-sig")
    raise SystemExit(main())


if __name__ == "__main__":
    entry()
