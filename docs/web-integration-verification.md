# FastAPI integration verification

**Date:** 2026-12-26. **Status:** Partial public web foundation. No claim of complete integration or uv test success. Instructor tests and `main.py` were not changed.

## Implemented routes and files

- New `dhaba/web.py`: FastAPI application, lifespan table/log initialization, APIRouter for `GET /` and `GET /menu`, Jinja2Templates, local `/static` mount. Menu data comes from `dhaba.orders.get_menu()` through `asyncio.to_thread`; no business logic is copied into a route.
- New `templates/base.html`, `home.html`, `menu.html` and `static/site.css`: minimal semantic public pages and local stylesheet. These are scaffolding for the later approved frontend; no account/order controls are displayed without working routes.
- New `tests/test_web_public.py`: public page, real menu value, OpenAPI and static-mount integration checks. It was not run under pytest because uv cannot resolve packages.
- Built-in FastAPI documentation routes `/docs`, `/redoc`, `/openapi.json` are available from the application. Explicit OpenAPI paths are `/` and `/menu`; `/static` is a mounted asset path.

## Exact commands and results

| Command | Outcome |
| --- | --- |
| `$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); uv sync` | Exit 1; PyPI `fastapi` fetch failed after three retries (connection refused). |
| `python -c "import runpy,tempfile,pathlib; from dhaba import config; config.DB_PATH=str(pathlib.Path(tempfile.gettempdir())/'dhaba_web_smoke.db'); t=runpy.run_path('tests/test_web_public.py'); t['test_home_and_menu_show_real_dishes'](); t['test_openapi_and_local_static_mount'](); print('public web smoke passed')"` | Exit 0; both TestClient checks passed using system Python packages. This is not `uv run pytest`. |
| `python -m compileall -q dhaba/web.py` | Exit 0. |
| `python -c "from dhaba.web import app; print(app.title, sorted(app.openapi()['paths']))"` | Exit 0; `Dhaba Express ['/', '/menu']`. |
| `python -c "from fastapi.testclient import TestClient; from dhaba.web import app; c=TestClient(app); print({p:c.get(p).status_code for p in ['/docs','/redoc','/openapi.json']})"` | Exit 0; `/docs`, `/redoc` and `/openapi.json` each returned 200 under system Python. |
| `$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); $env:UV_OFFLINE='1'; uv run pytest tests/test_web_public.py tests/test_1_database.py tests/test_2_decorators.py tests/test_3_accounts.py tests/test_4_orders.py tests/test_5_services.py tests/test_6_kitchen.py tests/test_7_app.py -v` | Exit 1 before collection; offline cache lacks `argon2-cffi`. **0 collected; 0 passed; 0 failed.** |
| `$env:UV_CACHE_DIR = (Join-Path (Get-Location) '.uv-cache'); $env:UV_OFFLINE='1'; uv run uvicorn dhaba.web:app --host 127.0.0.1 --port 8000` | Exit 1 before server startup; same missing `argon2-cffi` cache error. |

The actual planned startup command is `uv run uvicorn dhaba.web:app --host 127.0.0.1 --port 8000`; it has not successfully started in the uv environment. System-Python TestClient did exercise the FastAPI lifespan and HTTP handlers.

## Blockers

1. PyPI is unreachable, uv packages remain uninstalled and `uv.lock` is absent. Rerun `uv sync`, instructor tests and new web tests when package access is available.
2. C-101 web kitchen/report authorization and C-102 browser session semantics are unanswered. No account mutations, protected order, kitchen or report routes were added. C-103 also blocks core `build_report`.
3. The public pages are intentionally minimal. Full responsive design, local image/icon/font assets, accessibility and browser review remain later approved tasks.
