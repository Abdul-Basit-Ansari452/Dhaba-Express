# Core implementation verification record

**Date:** 2026-12-26. **Scope:** Instructor CLI/domain code only. **Status:** Partial and unverified by pytest. Instructor tests were not modified.

## Dependency blocker

`$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); uv sync` failed after three retries fetching `https://pypi.org/simple/jinja2/` because the connection was refused. `$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); $env:UV_OFFLINE='1'; uv run pytest -v` failed before collection because `argon2-cffi` is not in the uv cache. System Python has `argon2`, `httpx2`, `dotenv` and `fastapi`, but no `pytest` or `ruff`; it is not the uv-managed environment. Thus **no instructor test cases were collected, passed or failed** in this phase. No `uv.lock` exists.

## Checks completed outside pytest

| Check | Command | Result and limit |
| --- | --- | --- |
| Syntax compilation | `python -m compileall -q dhaba main.py` | Exit 0. Uses system Python, not uv environment. |
| Database/account/order smoke | `python -c` script creating a temporary SQLite DB, registering/logging in, placing chai ×2, and persisting `paid` | Exit 0; printed `core smoke passed 1`. Does not cover all instructor cases. |
| Kitchen failure isolation smoke | `python -c` script with mocked payment/weather, two orders | Exit 0; first order `failed`, second `delivered`, persisted statuses matched, estimate 30. Payment failure traceback logged by `logger.exception`. |
| CLI dispatch smoke | PowerShell here-string piped to `python -`; checked signed-out order gate, valid order total, own-orders line, malformed/unknown input | Exit 0; printed `CLI smoke passed`. Expected bad-argument tracebacks were logged for missing order dish and extra menu arguments. |

## Remaining verification

The final requested `$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); $env:UV_OFFLINE='1'; uv run pytest` also exited 1 before collection with the same missing `argon2-cffi` cache error. A final `python -m compileall -q dhaba main.py` exited 0. `rg` found one remaining application `NotImplementedError`, in `build_report`.

Once registry access is available, run `uv sync`, then each milestone command `uv run pytest tests/test_1_database.py` through `tests/test_7_app.py`, then `uv run pytest -v` and `uv run ruff check .`. Add focused tests for uncovered acceptance criteria. The report module's `build_report` remains a placeholder pending C-103 best-seller semantics; CLI `report` therefore cannot complete. Do not mark core tasks complete or claim the 35 tests pass until those checks succeed.
