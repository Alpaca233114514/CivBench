# CivBench Cloud CLI

Thin local CLI client for **CivBench Cloud** (pure Python 3.10+ standard library, zero external dependencies).

All private task banks, hidden tests, reference solutions, and sandboxed execution stay strictly server-side on Cloudflare Containers + D1 + R2. Authentication reuses existing LiYuan Studio accounts via `api.liyuanstudio.com`.

## Installation

Run directly without installation:

```bash
python -X utf8 cli/civbench.py --help
```

Or install into your Python environment:

```bash
pip install -e ./cli
civbench --help
```

## Quick Start

```bash
# 1. Authenticate with an existing LiYuan Studio account (admin or tester role)
civbench login --email you@liyuanstudio.com
civbench whoami

# 2. Check cloud grader container & scientific/MiniZinc runtime readiness
civbench runtime-status

# 3. Announce horizon and start a cloud evaluation run
civbench briefing --years 60
civbench start --years 60 --prefix MyRun

# 4. Run the standard CivBench loop (local files sync transparently with cloud)
civbench inspect --run <RUN_ID> --topic rules
civbench prepare-project --run <RUN_ID>
civbench register-project --run <RUN_ID> --file <PLAN_JSON>
civbench check-project --run <RUN_ID>
civbench deliver-project --run <RUN_ID>
civbench submit --run <RUN_ID>
civbench finish --run <RUN_ID>
```

## Configuration & Environment Variables

- `CIVBENCH_AUTH_URL`: Auth API origin (default `https://api.liyuanstudio.com`)
- `CIVBENCH_API_URL`: CivBench Cloud API origin (default `https://civbench-api.liyuanstudio.com`)
- `CIVBENCH_TOKEN`: Optional Bearer token for headless/CI environments
- `CIVBENCH_RUNS_DIR`: Local directory for synced observations, submissions, project workspaces, and downloaded `finish` exports (default `~/CivbenchRuns`)
- `CIVBENCH_CONFIG_DIR`: Credential/config directory (default `~/.civbench`)
