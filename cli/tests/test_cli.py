"""Unit tests for CivBench Cloud thin local CLI (zero server internals required)."""

from __future__ import annotations

import base64
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import io
import json
import os
from pathlib import Path
import sys
import tarfile
import tempfile
import threading
import unittest

CLI_ROOT = Path(__file__).resolve().parents[1]
if str(CLI_ROOT) not in sys.path:
    sys.path.insert(0, str(CLI_ROOT))

from civbench_cli.main import main  # noqa: E402


def _make_tar_gz_bytes(files: dict[str, str]) -> bytes:
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tf:
        for name, content in files.items():
            raw = content.encode("utf-8")
            info = tarfile.TarInfo(name=name)
            info.size = len(raw)
            tf.addfile(info, io.BytesIO(raw))
    return buf.getvalue()


class MockCloudHandler(BaseHTTPRequestHandler):
    token_value = "cb_live_mock_token_123456"
    deliver_calls = 0
    logged_out = False

    def log_message(self, format: str, *args) -> None:
        return

    def _send_json(self, status: int, data: dict) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _check_auth(self) -> bool:
        return self.headers.get("Authorization") == f"Bearer {self.token_value}" and not self.__class__.logged_out

    def _read_json(self) -> dict:
        n = int(self.headers.get("Content-Length", "0") or "0")
        return json.loads(self.rfile.read(n).decode("utf-8")) if n > 0 else {}

    def do_GET(self) -> None:
        if not self._check_auth():
            self._send_json(401, {"ok": False, "error": "unauthorized"})
            return
        if self.path == "/api/civbench/me":
            self._send_json(200, {"ok": True, "user": {"id": "u1", "email": "admin@liyuanstudio.com", "role": "admin"}})
            return
        if self.path == "/api/civbench/runs/run_001/next":
            self._send_json(
                200,
                {
                    "run_id": "run_001",
                    "next": {"year": 0, "answer_file": "year_000_revision_000.json", "observation_file": "year_000_revision_000.json"},
                },
            )
            return
        if self.path == "/api/civbench/jobs/job_deliver_1":
            self._send_json(
                200,
                {
                    "job_id": "job_deliver_1",
                    "status": "succeeded",
                    "result": {"result": {"project_event": {"kind": "delivery", "receipt": {"accepted": True}}}},
                },
            )
            return
        if self.path == "/api/civbench/jobs/job_finish_1":
            self._send_json(
                200,
                {
                    "job_id": "job_finish_1",
                    "status": "succeeded",
                    "export_id": "v001",
                    "result": {
                        "export_id": "v001",
                        "result": {"run_id": "run_001", "export_id": "v001", "files": {"summary": "summary.md"}},
                    },
                },
            )
            return
        if self.path == "/api/civbench/runs/run_001/exports/v001/download":
            raw = _make_tar_gz_bytes({"summary.md": "# CivBench Export\nScore: 88.0\n"})
            self.send_response(200)
            self.send_header("Content-Type", "application/gzip")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return
        self._send_json(404, {"ok": False, "error": f"unhandled GET {self.path}"})

    def do_POST(self) -> None:
        body = self._read_json()
        if self.path == "/api/auth/cli/login":
            if body.get("email") == "admin@liyuanstudio.com" and body.get("password") == "StrongPass!12345":
                self.__class__.logged_out = False
                self._send_json(
                    200,
                    {
                        "token": self.token_value,
                        "tokenInfo": {"id": "tok-1", "name": body.get("label", "cli"), "scopes": ["civbench:run"]},
                        "user": {"id": "u1", "email": "admin@liyuanstudio.com", "role": "admin"},
                    },
                )
            else:
                self._send_json(401, {"error": "bad credentials"})
            return
        if self.path == "/api/auth/cli/logout":
            self.__class__.logged_out = True
            self._send_json(200, {"ok": True})
            return
        if not self._check_auth():
            self._send_json(401, {"ok": False, "error": "unauthorized"})
            return
        if self.path == "/api/civbench/runs":
            self._send_json(
                201,
                {
                    "run_id": "run_001",
                    "next": {"year": 0, "answer_file": "year_000_revision_000.json", "observation_file": "year_000_revision_000.json"},
                },
            )
            return
        if self.path == "/api/civbench/runs/run_001/prepare-project":
            ws_bytes = _make_tar_gz_bytes({"runner.py": "print('[]')\n", "ISSUE.md": "# Issue\n", "plan.json": "{}\n", "research.md": "# Notes\n"})
            self._send_json(
                200,
                {
                    "phase": 0,
                    "workspace": "work/energy-service",
                    "issue": "work/energy-service/ISSUE.md",
                    "workspace_archive_b64": base64.b64encode(ws_bytes).decode("ascii"),
                },
            )
            return
        if self.path == "/api/civbench/runs/run_001/deliver-project":
            self.__class__.deliver_calls += 1
            self.assert_ws = body.get("workspace_archive_b64")
            self._send_json(202, {"ok": True, "async": True, "job_id": "job_deliver_1", "status": "queued"})
            return
        if self.path == "/api/civbench/runs/run_001/finish":
            self._send_json(202, {"ok": True, "async": True, "job_id": "job_finish_1", "status": "queued"})
            return
        self._send_json(404, {"ok": False, "error": f"unhandled POST {self.path}"})


class ThinCliTest(unittest.TestCase):
    def setUp(self):
        self._old_env = dict(os.environ)
        self.tmp = tempfile.TemporaryDirectory()
        self.cfg_dir = Path(self.tmp.name) / "cfg"
        self.runs_dir = Path(self.tmp.name) / "runs"

        self.srv = ThreadingHTTPServer(("127.0.0.1", 0), MockCloudHandler)
        self.port = self.srv.server_address[1]
        self.thread = threading.Thread(target=self.srv.serve_forever, daemon=True)
        self.thread.start()

        base = f"http://127.0.0.1:{self.port}"
        os.environ["CIVBENCH_CONFIG_DIR"] = str(self.cfg_dir)
        os.environ["CIVBENCH_RUNS_DIR"] = str(self.runs_dir)
        os.environ["CIVBENCH_AUTH_URL"] = base
        os.environ["CIVBENCH_API_URL"] = base
        os.environ["CIVBENCH_FINISH_PROGRESS"] = "0"
        os.environ.pop("CIVBENCH_TOKEN", None)

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        self.tmp.cleanup()
        os.environ.clear()
        os.environ.update(self._old_env)

    def _run_cli(self, argv: list[str]) -> tuple[int, dict]:
        buf = io.StringIO()
        old_stdout = sys.stdout
        sys.stdout = buf
        try:
            code = main(argv)
        finally:
            sys.stdout = old_stdout
        return code, json.loads(buf.getvalue())

    def test_login_start_prepare_deliver_finish_logout(self):
        code, login = self._run_cli(
            ["login", "--email", "admin@liyuanstudio.com", "--password", "StrongPass!12345"]
        )
        self.assertEqual(code, 0)
        self.assertEqual(login["user"]["email"], "admin@liyuanstudio.com")

        code, who = self._run_cli(["whoami"])
        self.assertEqual(code, 0)
        self.assertEqual(who["user"]["role"], "admin")

        code, started = self._run_cli(["start", "--years", "30"])
        self.assertEqual(code, 0)
        self.assertTrue(Path(started["next"]["observation_file"]).is_file())

        code, prep = self._run_cli(["prepare-project", "--run", "run_001"])
        self.assertEqual(code, 0)
        ws = Path(prep["workspace"])
        self.assertTrue((ws / "runner.py").is_file())
        self.assertTrue((ws / "ISSUE.md").is_file())

        # Local edit should be preserved on repeated prepare-project
        (ws / "runner.py").write_text("# user edit\nprint('[]')\n", encoding="utf-8")
        code, _ = self._run_cli(["prepare-project", "--run", "run_001"])
        self.assertEqual(code, 0)
        self.assertIn("# user edit", (ws / "runner.py").read_text(encoding="utf-8"))

        code, delivered = self._run_cli(["deliver-project", "--run", "run_001"])
        self.assertEqual(code, 0)
        self.assertTrue(delivered["project_event"]["receipt"]["accepted"])

        code, finished = self._run_cli(["finish", "--run", "run_001"])
        self.assertEqual(code, 0)
        summary_file = Path(finished["files"]["summary"])
        self.assertTrue(summary_file.is_file())
        self.assertIn("Score: 88.0", summary_file.read_text(encoding="utf-8"))

        code, logged_out = self._run_cli(["logout"])
        self.assertEqual(code, 0)
        self.assertTrue(logged_out["ok"])

        code, who_after = self._run_cli(["whoami"])
        self.assertEqual(code, 2)
        self.assertFalse(who_after["ok"])


if __name__ == "__main__":
    unittest.main()
