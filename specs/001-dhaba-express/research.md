# Technical research and decisions

**Status:** Draft evidence register. Sources were checked for planning; no package was installed. Versions will be selected by uv resolution and recorded in `uv.lock`, not guessed here.

| Topic | Evidence | Decision / requirement link |
| --- | --- | --- |
| Existing Python/dependencies | `pyproject.toml` requires `>=3.11`; contains `argon2-cffi`, `httpx2`, `python-dotenv`, dev `pytest`. PDF pp. 3–7, 50 use uv. | Preserve entries and constraint; add only web/dev needs with uv (NFR-001/002). |
| Database | PDF p. 50 gives `sqlite3.connect`, `sqlite3.Row`, commit/rollback/close; `database.py` declares schema. | Keep SQLite and `connect` context manager; no ORM or migration for baseline (FR-001/002). |
| Async concurrency | PDF pp. 40–43, 54–55 specifies `to_thread` for blocking work, timeout, TaskGroup and Semaphore. | Keep these in existing modules; do not move cooking into a queue (FR-009–FR-012, NFR-005). |
| Template engine | FastAPI [template documentation](https://fastapi.tiangolo.com/advanced/templates/) describes `Jinja2Templates`, `TemplateResponse` and StaticFiles. | Add `jinja2`, server-render HTML, local static assets (FR-017, UI-001–005). |
| HTML forms | FastAPI [form documentation](https://fastapi.tiangolo.com/tutorial/request-forms/) says `python-multipart` is needed for form parsing. | Add production `python-multipart` for account/order/action forms (FR-017). |
| Web tests | FastAPI [testing documentation](https://fastapi.tiangolo.com/tutorial/testing/) uses TestClient and states HTTPX is needed; current FastAPI site notes `httpx2` or `httpx` in optional standard dependencies. | Verify resolved TestClient compatibility; add `httpx` to dev dependencies only if needed (NFR-003). Keep instructor's `httpx2`. |
| Server | FastAPI [package documentation](https://fastapi.tiangolo.com/) lists Uvicorn as an ASGI server. | Add `uvicorn` production dependency and run via `uv run uvicorn` (FR-017). |
| Browser session | CLI `app.Session` holds one user process-locally; no web session is defined. `clarifications.md` C-102 is pending. | Recommend signed cookie with server-side user lookup and CSRF verification, but do not select or add `itsdangerous` before approval (FR-017, security). |
| REST surface | PDF p. 59 sketches `GET /menu` and `POST /orders` as FastAPI examples; master spec approves web presentation, not a separate JSON product. | Use those paths for HTML contracts provisionally; no extra JSON API routes without approval (FR-017). |
| UI assets | `image-assets.md` lists only planned images; none is currently licensed or generated. | Serve local WebP and local icon/font assets only after rights/provenance review (UI-001–005). |

## Alternatives considered

- **ORM or second database:** adds infrastructure and obscures the instructor's `with`/`yield`/SQL exercise. Rejected for baseline (PDF pp. 49–53).
- **SPA framework:** user explicitly requests Jinja2/vanilla JavaScript. Rejected.
- **Separate JSON API:** no client or acceptance requirement demands it. Defer; HTML forms remain the contract.
- **Process-global browser session:** would mix users. Rejected; C-102 selects the per-client mechanism.
- **Staff roles:** optional p. 59 bonus, not baseline. Await C-101 if requested.

## Open decisions

C-101 web kitchen/report access, C-102 browser session lifetime/logout/implementation, C-103 best-seller ranking/tie; C-202 SQLite foreign-key enforcement and C-201 exact web route outcomes are technical-plan review points. No unresolved item is silently treated as approved.
