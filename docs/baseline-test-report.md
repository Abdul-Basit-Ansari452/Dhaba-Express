# Environment setup and baseline test report

**Date:** 2026-12-26 (Asia/Karachi). **Scope:** Environment configuration only; no business code or instructor tests changed. **Outcome:** Partial setup, baseline test collection blocked by unavailable package registry/cache. No test pass/fail count can be reported.

## Initial state

- `pyproject.toml`: `requires-python = ">=3.11"`; production `argon2-cffi`, `httpx2`, `python-dotenv`; dev `pytest`. These instructor entries were preserved.
- `uv --version`: `uv 0.12.1 (329541a50 2026-07-31 x86_64-pc-windows-msvc)`.
- No `.venv` or `uv.lock` at start. No `.git` directory in this workspace; Git tracking/commit cannot be verified here.
- `.gitignore` already excluded `.venv/`, `.env`, `__pycache__/`, `.pytest_cache/`, `*.db`, `*.log`, and `report.json`.

## Exact commands and observed results

Commands ran from `D:\Python_for_FastAPI_student_kit\dhaba-starter` in PowerShell, in this order. The environment assignments shown were applied in the same command invocation.

| Command | Result |
| --- | --- |
| `uv --version` | Exit 0; uv 0.12.1. |
| `uv sync` | Exit 1; default cache under `C:\Users\Abdul Basit\AppData\Local\uv\cache` could not be opened (access denied). |
| `$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); uv sync` | Exit 1; created `.venv` using CPython 3.13.7, then failed to fetch `https://pypi.org/simple/httpx2/` after three retries (connection refused). |
| `$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); uv add --offline fastapi jinja2 python-multipart uvicorn` | Exit 1; offline cache lacked `argon2-cffi`, so resolution could not complete. No package declaration was added by this attempt. |
| `$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); uv add --frozen fastapi jinja2 python-multipart uvicorn` | Exit 0; added production dependency declarations only, without lock/sync. |
| `$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); uv add --dev --frozen ruff` | Exit 0; added dev dependency declaration only, without lock/sync. |
| `$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); uv sync --offline` | Exit 1; offline cache lacked `argon2-cffi`. |
| `$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); $env:UV_OFFLINE = '1'; uv run pytest -v` | Exit 1 before pytest collection; same missing `argon2-cffi` resolution error. **Collected 0 cases; 0 passed; 0 failed; 35 instructor cases unverified.** |
| `$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); uv run --no-sync python --version` | Exit 0; Python 3.13.7 in `.venv`. |
| `uv pip list --python .venv\Scripts\python.exe` | Exit 0; no installed project packages listed. |

`git status --short` was attempted during inspection and failed because this workspace is not a Git repository. No `uv init`, `requirements.txt`, alternative package manager, application implementation or test modification was used.

## Changes made

- `pyproject.toml`: added declared production dependencies `fastapi`, `jinja2`, `python-multipart`, `uvicorn`; added dev `ruff`. Preserved `>=3.11`, `argon2-cffi`, `httpx2`, `python-dotenv`, `pytest`, and pytest `pythonpath`. Added minimal `[tool.ruff]` with `target-version = "py311"` and `line-length = 88`; no instructor code was reformatted or lint-suppressed.
- `.gitignore`: added `.ruff_cache/`, `.uv-cache/`, `.coverage`, `htmlcov/`; existing ignore entries remain.
- `.venv`: uv-created with interpreter only. `.uv-cache`: local writable uv cache. Both are ignored. `uv.lock` was **not** generated because resolution failed.
- Updated `tasks.md`/`quickstart.md` to describe partial status. No task checkbox was marked complete.

## Remaining blockers and next exact checks

Package registry access or a complete approved offline cache is required. Once available, from the project root run `$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); uv sync`, verify `uv.lock` exists, then run `$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); uv run pytest -v`. Record every collected instructor case and its outcome. The 22 starter `NotImplementedError` functions are expected to cause failures after collection; do not treat the pre-collection environment error as a test failure. A Git repository/remote is needed before claiming `uv.lock` is committed. Clarifications C-101/C-102/C-103 and specification approvals still block business/web implementation.
