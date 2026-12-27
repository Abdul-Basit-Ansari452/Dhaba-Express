# Dhaba Express quickstart

**Updated:** 2026-12-27. Python `>=3.11` and uv are required. The instructor CLI and FastAPI website run with the resolved `uv.lock`; C-103 report ranking/tie approval remains open.

```powershell
uv sync --locked
Copy-Item .env.example .env
$sessionSecret = uv run python -c "import secrets; print(secrets.token_urlsafe(48))"
(Get-Content .env) -replace '^WEB_SESSION_SECRET=$', ('WEB_SESSION_SECRET=' + $sessionSecret) | Set-Content .env
uv run python main.py
```

In a separate terminal, start the current public website:

```powershell
uv run uvicorn dhaba.web:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/` for Home, `/menu` for the stored menu, `/register` or `/login` for browser access, `/orders` for own orders, `/kitchen` for processing, `/report` for real sales, and `/docs` for current OpenAPI documentation. CLI and FastAPI lifespan both initialize the SQLite tables and seed the four documented dishes. `.env` and generated database/log/report files are ignored. The fake payment company can fail; the weather service falls back to 30 minutes on errors.

Run verification:

```powershell
uv run pytest -v
uv run ruff check .
uv run ruff format --check .
```

This restricted Windows workspace requires test-only settings for Pytest's temporary paths. See [verification report](../../docs/final-test-report.md) for the exact local commands and results. `uv sync --locked --offline` also passed here. No `uv init` or alternative dependency manager is needed.
