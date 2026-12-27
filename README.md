# Dhaba Express

Dhaba Express is the instructor's Python restaurant order-system project. Its CLI passes all 35 instructor tests. The FastAPI/Jinja2 website now serves the same domain functions for accounts, one-dish orders, kitchen processing and sales reporting.

## Instructor-required behavior

- Register and log in with Argon2 password hashes; reject duplicate usernames and passwords shorter than eight characters.
- Show the seeded menu; place one-dish orders with quantity 1–20; show only the signed-in user's orders.
- Simulate payment with a two-second timeout and up to three attempts. Process waiting orders concurrently with two stoves by default; record `placed`, `paid`, `cooked`, `delivered`, or `failed`.
- Estimate 50 minutes when current precipitation is above zero, otherwise 30 minutes; log a warning and use 30 minutes if weather data is unavailable.
- Produce an all-status order count, delivered-only revenue, best seller, and JSON report. The report works for the tested cases; best-seller ranking and tie semantics remain open under C-103.
- Provide readable CLI replies and a useful log without storing passwords or secrets in logs.

The payment company and rider wait are simulations. No real charge or live rider tracking occurs.

Weather data comes from [Open-Meteo](https://open-meteo.com/en/). Its [API data licence](https://open-meteo.com/en/license) is CC BY 4.0; the default free API has [non-commercial-use terms](https://open-meteo.com/en/terms). Review the applicable terms before any external/commercial use.

## Technology and architecture

Python `>=3.11`, uv, SQLite, Argon2, `httpx2`, FastAPI, Jinja2, HTML5, CSS3, vanilla JavaScript, Pytest, and Ruff. `main.py` starts the instructor CLI. The `dhaba` package owns business rules; `dhaba/web.py` renders HTML over those functions and `dhaba/web_auth.py` protects browser actions. Templates render stored values; local WebP food images are illustrative. There is no ORM, second database, queue, or frontend framework.

```text
main.py                 CLI entry point
dhaba/app.py            CLI commands and process-local session
dhaba/database.py       SQLite schema, seed menu, transaction context manager
dhaba/accounts.py       registration and login
dhaba/orders.py         menu and order persistence
dhaba/services.py       simulated payment and live-weather estimate
dhaba/kitchen.py        concurrent order processing
dhaba/report.py         delivered-sales report and JSON saver
dhaba/web.py            FastAPI HTML routes and static/template setup
dhaba/web_auth.py       signed browser sessions and CSRF verification
templates/              Jinja2 Home, Menu, accounts, orders, kitchen, report
static/                 CSS, JavaScript, local WebP images
tests/                  seven untouched instructor modules and added checks
docs/                   instructor PDF, specifications, review reports
```

See [architecture](docs/architecture.md), [instructor requirements](docs/instructor-requirements.md), and [requirement coverage](docs/requirement-coverage.md) for details.

## Install uv and set up the environment

Install uv using the [official uv installation guide](https://docs.astral.sh/uv/getting-started/installation/). On Windows PowerShell, its documented standalone installer command is:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Then, in this existing project (do not run `uv init`):

```powershell
uv --version
uv sync
Copy-Item .env.example .env
$sessionSecret = uv run python -c "import secrets; print(secrets.token_urlsafe(48))"
(Get-Content .env) -replace '^WEB_SESSION_SECRET=$', ('WEB_SESSION_SECRET=' + $sessionSecret) | Set-Content .env
```

On macOS/Linux, use the platform command in the same official guide, then `uv sync` and `cp .env.example .env`. uv manages the project-local `.venv`. The resolved `uv.lock` is present; `uv sync --locked --offline` succeeded in this workspace. Commit the lockfile when using a Git repository. The [uv lock/sync documentation](https://docs.astral.sh/uv/concepts/projects/sync/) explains these commands.

### Environment variables

Copy `.env.example` and set values for your local environment. `.env` is ignored by Git.

| Name | Example/default | Purpose |
| --- | --- | --- |
| `DB_PATH` | `dhaba.db` | SQLite file path; parent directory must exist and be writable. |
| `LOG_FILE` | `dhaba.log` | Rotating application log path; parent directory must exist and be writable. |
| `WEATHER_URL` | Open-Meteo forecast endpoint | Weather API URL. |
| `STOVES` | `2` | Concurrent cooking slots. Use a positive integer. |
| `PAYMENT_TIMEOUT` | `2` | Simulated payment timeout in seconds. Use a positive number. |
| `WEB_SESSION_SECRET` | Generated local secret | Required for browser forms and sessions; at least 32 characters. Never commit it. |
| `WEB_SESSION_MAX_AGE` | `3600` | Session and form-token lifetime in seconds. |
| `WEB_SECURE_COOKIES` | `false` locally; `true` over HTTPS | Force Secure cookies behind an HTTPS proxy. |

The browser uses signed HttpOnly SameSite cookies, server-validated user identity, and CSRF tokens on state-changing forms. Any authenticated user may run Kitchen and view the global Report, matching the approved clarification; do not use this deployment model where a separate staff-only role is required.

### Database setup

CLI startup and FastAPI lifespan both call `create_tables()`. It creates `users`, `menu`, and `orders` in SQLite and seeds chai, naan, karahi, and biryani if absent. No migration tool is present. Back up the SQLite file before manual data changes. SQLite foreign-key declarations exist, but connection-level enforcement is currently off; see [security review](docs/security-review.md).

## Run the application

After a successful `uv sync`, the intended project commands are:

```powershell
uv run python main.py
uv run uvicorn dhaba.web:app --host 127.0.0.1 --port 8000
```

The verified uv-managed web startup command in this workspace is:

```powershell
uv run uvicorn dhaba.web:app --host 127.0.0.1 --port 8766
```

It served `/`, `/menu`, `/register`, `/login`, `/docs`, `/openapi.json`, CSS and a local dish image with HTTP 200. Authenticated route behavior is covered by integration tests. A deterministic CLI register → order → cook → report workflow passes under uv/Pytest.

## Tests and quality checks

Once uv resolution succeeds, run:

```powershell
uv run pytest -v
uv run ruff check .
uv run ruff format --check .
```

The seven instructor test modules contain 30 test functions, parameterized into 35 cases. All 35 instructor cases and 28 added cases pass: **63/63 tests** in `uv run pytest -v`. Project-wide Ruff lint and format checks pass. This restricted Windows sandbox requires temporary-directory settings for Pytest; the exact commands and remaining gates are in the [verification report](docs/final-test-report.md).

## Web routes and API documentation

| Route | Current behavior |
| --- | --- |
| `GET /` | Public Home with a real menu preview. |
| `GET /menu` | Public menu with stored dish names and prices. |
| `GET/POST /register`, `GET/POST /login`, `POST /logout` | Browser account forms and signed sessions. |
| `GET/POST /orders` | Own-order list and single-dish order form submission. |
| `GET /kitchen`, `POST /kitchen/process` | Protected processing of waiting orders and actual results. |
| `GET/POST /report` | Protected current summary and JSON report generation. |
| `GET /docs`, `GET /redoc`, `GET /openapi.json` | FastAPI-generated documentation/schema. |
| `/static/*` | Local CSS, JavaScript, and WebP images. |

The OpenAPI paths above document HTML web routes. The approved [API contract](specs/001-dhaba-express/contracts/api.md) does not include a separate JSON business API; payment, weather, and status transitions are invoked through Kitchen rather than exposed as unsupported standalone controls.

## Screenshots and current limits

No browser screenshots are available: headless Chrome and Edge could not launch in this restricted environment. [UI/UX review](docs/ui-ux-review.md) documents the attempted viewport checks and source/HTTP checks completed instead. This also means the instructor's screenshot/video hand-in evidence is outstanding.

The project is **not yet fully verified**: browser visual/accessibility checks, local licensed font/Lucide assets, C-103 ranking/tie approval, and instructor hand-in evidence remain. See [deployment guide](docs/deployment-guide.md) before considering external use.
