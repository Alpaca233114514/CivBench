"""HTTP client, credential store, and safe archive helpers for CivBench thin local CLI."""

from __future__ import annotations

import base64
import io
import json
import os
from pathlib import Path
import stat
import sys
import tarfile
import time
import urllib.error
import urllib.parse
import urllib.request

DEFAULT_AUTH_URL = "https://api.liyuanstudio.com"
DEFAULT_API_URL = "https://civbench-api.liyuanstudio.com"
ALLOWED_WORKSPACE_SUFFIXES = {".py", ".md", ".json", ".csv", ".txt"}
MAX_WORKSPACE_BYTES = 2_000_000


class CliError(Exception):
    def __init__(self, message: str, *, payload: dict | None = None, exit_code: int = 2):
        super().__init__(message)
        self.payload = payload
        self.exit_code = exit_code


def config_dir() -> Path:
    custom = os.environ.get("CIVBENCH_CONFIG_DIR", "").strip()
    return Path(custom).expanduser() if custom else Path.home() / ".civbench"


def credentials_path() -> Path:
    return config_dir() / "credentials.json"


def config_path() -> Path:
    return config_dir() / "config.json"


def _write_private_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if os.name != "nt":
        try:
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR)
        except OSError:
            pass


def load_config() -> dict:
    p = config_path()
    saved: dict = {}
    if p.is_file():
        try:
            parsed = json.loads(p.read_text(encoding="utf-8"))
            if isinstance(parsed, dict):
                saved = parsed
        except (OSError, ValueError):
            saved = {}
    return {
        "auth_url": os.environ.get("CIVBENCH_AUTH_URL", "").strip() or saved.get("auth_url") or DEFAULT_AUTH_URL,
        "api_url": os.environ.get("CIVBENCH_API_URL", "").strip() or saved.get("api_url") or DEFAULT_API_URL,
        "runs_dir": os.environ.get("CIVBENCH_RUNS_DIR", "").strip()
        or saved.get("runs_dir")
        or str((Path.home() / "CivbenchRuns").resolve()),
    }


def save_config(updates: dict) -> dict:
    p = config_path()
    current: dict = {}
    if p.is_file():
        try:
            current = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            current = {}
    for key in ("auth_url", "api_url", "runs_dir"):
        val = updates.get(key)
        if isinstance(val, str) and val.strip():
            current[key] = val.strip().rstrip("/") if key.endswith("_url") else str(Path(val).expanduser().resolve())
    _write_private_json(p, current)
    return load_config()


def load_credentials() -> dict | None:
    env_token = os.environ.get("CIVBENCH_TOKEN", "").strip()
    if env_token:
        return {"token": env_token, "source": "env"}
    p = credentials_path()
    if not p.is_file():
        return None
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        if isinstance(data, dict) and isinstance(data.get("token"), str) and data["token"].strip():
            return data
    except (OSError, ValueError):
        return None
    return None


def save_credentials(data: dict) -> None:
    _write_private_json(credentials_path(), data)


def clear_credentials() -> None:
    p = credentials_path()
    if p.exists():
        p.unlink()


def require_token() -> str:
    creds = load_credentials()
    if not creds or not creds.get("token"):
        raise CliError("未登录 CivBench 云端账户；请先运行 `civbench login` 或设置环境变量 CIVBENCH_TOKEN")
    return str(creds["token"])


def http_request_json(
    url: str,
    *,
    method: str = "GET",
    payload: dict | None = None,
    token: str | None = None,
    timeout: float = 60.0,
) -> tuple[int, dict]:
    headers = {"Accept": "application/json", "User-Agent": "civbench-cli/0.3.3"}
    body: bytes | None = None
    if payload is not None:
        headers["Content-Type"] = "application/json; charset=utf-8"
        body = json.dumps(payload, ensure_ascii=False, allow_nan=False).encode("utf-8")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            return resp.status, json.loads(raw.decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        try:
            parsed = json.loads(raw.decode("utf-8"))
            if not isinstance(parsed, dict):
                parsed = {"ok": False, "error": str(parsed)}
        except Exception:
            parsed = {"ok": False, "error": raw.decode("utf-8", errors="replace")[:600] or f"HTTP {exc.code}"}
        return exc.code, parsed
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        raise CliError(f"无法连接服务端 {url}: {exc}") from exc


def http_download_bytes(url: str, *, token: str, timeout: float = 120.0) -> bytes:
    req = urllib.request.Request(
        url,
        headers={"Authorization": f"Bearer {token}", "User-Agent": "civbench-cli/0.3.3"},
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:400]
        raise CliError(f"下载失败 (HTTP {exc.code}): {detail}") from exc
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise CliError(f"下载失败: {exc}") from exc


def pack_local_workspace(workspace: Path) -> str:
    """Validate and pack local project workspace (<=2MB, no symlinks, allowed text/code files only)."""
    root = workspace.resolve()
    if not root.is_dir():
        raise CliError(f"本地项目目录不存在，请先运行 prepare-project: {workspace}")

    buf = io.BytesIO()
    total = 0
    with tarfile.open(fileobj=buf, mode="w:gz", compresslevel=6) as tf:
        for current_root, dirnames, filenames in os.walk(root):
            kept: list[str] = []
            for dname in sorted(dirnames):
                if dname == "__pycache__":
                    continue
                dpath = Path(current_root) / dname
                if dpath.is_symlink():
                    raise CliError(f"项目仓库禁止包含符号链接目录: {dpath.relative_to(root).as_posix()}")
                kept.append(dname)
            dirnames[:] = kept
            for fname in sorted(filenames):
                full = Path(current_root) / fname
                if full.is_symlink():
                    raise CliError(f"项目仓库禁止包含符号链接文件: {full.relative_to(root).as_posix()}")
                if not full.is_file():
                    continue
                if full.suffix.lower() not in ALLOWED_WORKSPACE_SUFFIXES:
                    raise CliError(f"项目仓库仅允许 .py/.md/.json/.csv/.txt 文件（发现 {full.name}）")
                data = full.read_bytes()
                total += len(data)
                if total > MAX_WORKSPACE_BYTES:
                    raise CliError("项目提交总大小超过 2MB 限制")
                rel = full.relative_to(root).as_posix()
                info = tarfile.TarInfo(name=rel)
                info.size = len(data)
                info.mode = 0o644
                info.mtime = 0
                tf.addfile(info, io.BytesIO(data))
    return base64.b64encode(buf.getvalue()).decode("ascii")


def safe_extract_tar_gz_bytes(raw: bytes, target: Path, *, overwrite: bool = False) -> list[str]:
    target.mkdir(parents=True, exist_ok=True)
    resolved_root = target.resolve()
    extracted_files: list[str] = []
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as tf:
        for member in tf.getmembers():
            if member.issym() or member.islnk() or member.isdev() or member.isfifo():
                raise CliError(f"服务端归档包含非法成员: {member.name}")
            rel = Path(member.name)
            if rel.is_absolute() or ".." in rel.parts:
                raise CliError(f"服务端归档路径非法: {member.name}")
            dest = (resolved_root / rel).resolve()
            if not dest.is_relative_to(resolved_root):
                raise CliError(f"服务端归档路径越界: {member.name}")
            if member.isdir():
                dest.mkdir(parents=True, exist_ok=True)
            elif member.isfile():
                dest.parent.mkdir(parents=True, exist_ok=True)
                if dest.exists() and not overwrite:
                    continue
                stream = tf.extractfile(member)
                if stream is not None:
                    dest.write_bytes(stream.read())
                    extracted_files.append(rel.as_posix())
    return extracted_files


def poll_async_job(
    api_url: str,
    token: str,
    job_id: str,
    *,
    poll_interval: float = 1.5,
    max_wait_seconds: float = 1800.0,
) -> dict:
    """Poll GET /api/civbench/jobs/:job_id while streaming human-readable progress to stderr."""
    deadline = time.monotonic() + max_wait_seconds
    last_line = ""
    while True:
        status, data = http_request_json(
            f"{api_url.rstrip('/')}/api/civbench/jobs/{urllib.parse.quote(job_id)}",
            method="GET",
            token=token,
            timeout=30.0,
        )
        if status != 200:
            raise CliError(str(data.get("error") or f"查询云端任务失败 (HTTP {status})"), payload=data)

        job_status = data.get("status")
        progress = data.get("progress") if isinstance(data.get("progress"), dict) else {}
        stage = progress.get("stage") or job_status
        pct = progress.get("percent")
        line = f"[civbench-cloud] job={job_id} status={job_status} stage={stage}" + (
            f" ({pct}%)" if isinstance(pct, (int, float)) else ""
        )
        if line != last_line and os.environ.get("CIVBENCH_FINISH_PROGRESS", "1") != "0":
            print(line, file=sys.stderr, flush=True)
            last_line = line

        if job_status == "succeeded":
            return data
        if job_status == "failed":
            err_obj = data.get("error") if isinstance(data.get("error"), dict) else {"ok": False, "error": "云端任务执行失败"}
            raise CliError(str(err_obj.get("error") or "云端任务执行失败"), payload=err_obj)

        if time.monotonic() >= deadline:
            raise CliError(f"等待云端任务 {job_id} 超时；可稍后重新查询状态")
        time.sleep(poll_interval)
