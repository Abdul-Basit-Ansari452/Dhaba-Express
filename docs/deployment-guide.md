# Dhaba Express deployment guide

**Updated:** 2026-12-27. The CLI and HTML website pass automated tests, but external release still requires browser accessibility review, C-103 report ranking/tie approval, and instructor hand-in evidence. This workspace has no Git metadata, so the resolved `uv.lock` cannot be committed here.

## Prepare the host

1. Install uv and Python `>=3.11`; deploy the project with `uv.lock` and run `uv sync --locked`.
2. Provide a persistent writable SQLite location (`DB_PATH`), log path (`LOG_FILE`), and writable working directory for the generated `report.json`. Back up SQLite before changes; use one application process until concurrent file access is evaluated.
3. Set `WEB_SESSION_SECRET` to a unique random value of at least 32 characters through the environment or an untracked `.env`; set `WEB_SESSION_MAX_AGE` to a positive number of seconds. Do not reuse the example's blank value.
4. Put the site behind HTTPS and set `WEB_SECURE_COOKIES=true`. Keep `.env`, database files, logs, and generated reports out of Git. Review weather service terms and allow outbound HTTPS if live estimates are desired; failures fall back to 30 minutes.
5. Run `uv run pytest -v`, `uv run ruff check .`, and `uv run ruff format --check .` in the target environment. Complete the manual viewport, keyboard, focus, reduced-motion, form, and browser-console checks in [UI review](ui-ux-review.md).

## Start

```powershell
uv run uvicorn dhaba.web:app --host 127.0.0.1 --port 8000
```

The root URL is the website; `/docs` is FastAPI documentation. Register, log in, create one-dish orders from Menu, view My orders, process waiting orders in Kitchen, and generate the Report. Any authenticated user can use the global Kitchen/Report controls under approved C-101; no staff role exists. Payment is simulated and weather may fall back. The CLI remains available with `uv run python main.py`.
