# Dhaba Express — master functional specification

**Status:** Draft for review; no implementation authorization. **Source notation:** `PDF p.N` means page/slide N of `docs/instructor-requirements.pdf`; `Tn` means `tests/test_n_*.py`; `Starter` means an existing repository interface; `User` means the explicitly approved technical direction. Instructor-derived requirements have page citations. See [traceability-matrix.md](traceability-matrix.md) for module and test mapping.

## 1. Project overview

Dhaba Express is a small restaurant order system. The instructor assignment is a seven-milestone Python CLI that registers customers, accepts menu orders, simulates payment, cooks waiting orders concurrently, estimates delivery time from weather, and writes a sales report (PDF pp. 46–58). The approved extension presents those same capabilities through FastAPI and Jinja2 (User; PDF p. 59 describes a later FastAPI direction).

## 2. Problem statement

The starter contains schema, models, configuration, error types and command scaffolding, but 22 required functions raise `NotImplementedError` (Starter; `docs/repository-analysis.md`). It cannot yet run the documented order lifecycle. A web presentation is also absent. The work must complete the documented system while retaining its instructional architecture and tests.

## 3. Project objectives

- Complete all seven instructor milestones and the full CLI flow (PDF pp. 46–58).
- Preserve the instructor's demonstrable Python concepts and pass all 35 provided test cases (PDF pp. 49, 57–58).
- Add an English, responsive, accessible web delivery layer over the same business behavior (User).
- Make setup and verification reproducible with uv, pytest and Ruff (PDF pp. 3–7, 57; User).

## 4. Actors and supported roles

| Actor | Supported behavior | Source and boundary |
| --- | --- | --- |
| Customer / logged-in user | Register, log in, view menu, place order, view own orders | PDF pp. 46–47, 52–53; Starter `app.py` |
| CLI operator | Invokes `cook` and `report` after login | PDF p. 56; no distinct role model exists |
| Restaurant owner | Receives a sales report in the narrative | PDF p. 46; authorization beyond login is **not** specified |
| External payment simulator | May delay or fail; no real money moves | PDF pp. 48, 54; Starter `services.py`, README |
| Weather service | Supplies current precipitation for delivery estimate | PDF pp. 44, 47–48, 54 |

No staff or administrator account is part of baseline scope. PDF p. 59 proposes staff-only access as an optional bonus, not an assignment requirement.

## 5. Scope and 6. out of scope

**In scope:** SQLite persistence; seeded menu; account registration/login; one dish and quantity per order; own-order listing; simulated payment; concurrent cooking; weather-based estimate; JSON sales report; CLI commands; logging/errors; approved FastAPI/Jinja2 presentation of those capabilities (PDF pp. 46–58; User).

**Out of scope without approval:** real/online payment, payment credentials, rider dispatch or tracking, shopping cart, multi-dish order, inventory, staff role, account lockout, cancellation, recovery of interrupted orders, reviews, promotional statistics, and unrelated restaurant workflows. The last five are explicit optional ideas on PDF p. 59. No precise web route naming, account logout, session duration or role hierarchy is assumed.

## 7. Functional requirements

| ID | Requirement | Authority |
| --- | --- | --- |
| FR-001 | Initialize SQLite tables for users, menu and orders, and seed chai, naan, karahi and biryani without duplicating seed rows. | PDF pp. 49–50; Starter `database.py`; T1 |
| FR-002 | Provide a context-managed database connection with named rows, commit on success, rollback/re-raise on failure and guaranteed close. | PDF p. 50; T1 |
| FR-003 | Register a customer with username and password, reject passwords under eight characters, store only an Argon2 hash, return a `User`, and raise `UsernameTaken` for duplicate usernames. | PDF pp. 31, 47, 52; T3 |
| FR-004 | Authenticate by username and password and return the user; unknown username and wrong password raise the same `LoginFailed`. | PDF p. 52; T3 |
| FR-005 | Return a menu keyed by dish name with stored price and cooking duration. | PDF pp. 49, 53; Starter `models.py`, `database.py` |
| FR-006 | Place one-dish orders after validating dish and quantity; save total and initial `placed` status, and return an `Order`. | PDF pp. 47–48, 53; T4 |
| FR-007 | Return only a given user's orders; query orders by status; update both in-memory and persisted status; iterate all orders with `yield`. | PDF pp. 48, 53, 55; Starter `orders.py`; T4 |
| FR-008 | Register CLI command functions through `@command`, log elapsed time for async work through `@async_timer`, and retry only configured exceptions through `@retry`. | PDF pp. 49, 51; T2 |
| FR-009 | Attempt simulated payment under configured timeout, convert timeout/connection failures to `PaymentFailed`, and retry up to three total attempts. | PDF pp. 48, 54; T5 |
| FR-010 | Fetch current Karachi precipitation through a shared async HTTP client and return a 30- or 50-minute estimate; on weather failure log a warning and return 30. | PDF pp. 44, 47–48, 54; Starter `services.py`; T5 |
| FR-011 | Process only `placed` orders, concurrently, with one TaskGroup and shared stove semaphore; persist `paid`, `cooked`, `delivered`, or `failed` as appropriate. | PDF pp. 48, 55; T6 |
| FR-012 | Isolate payment failure to its order so other orders continue processing. | PDF pp. 48, 55; T6 |
| FR-013 | Build a report containing total orders, counts by status, delivered-only revenue, and a best-selling delivered dish or `None` when nothing sold; save report as JSON. | PDF pp. 47, 56; Starter `report.py`; T7 |
| FR-014 | Keep CLI commands for `register`, `login`, `menu`, `order`, `my-orders`, `cook`, and `report`; require login for the last four; show readable results, including order ID/dish/total, processed statuses, estimate and report. | PDF pp. 47, 56; Starter `app.py`; T7 |
| FR-015 | Convert known `DhabaError` and malformed command arguments to friendly CLI messages; log unexpected errors without crashing the command loop. | PDF pp. 47, 58; Starter `app.py`; T7 |
| FR-016 | Read settings from environment/`.env` in `config.py` and write useful rotating file logs via `logs.py`. | PDF pp. 14, 26–27, 49, 58; Starter `config.py`, `logs.py` |
| FR-017 | Expose approved account, menu, order, own-orders, kitchen result and report flows through FastAPI handlers and Jinja2 pages that reuse the domain functions. | User; PDF p. 59 as extension context |
| FR-018 | Preserve `main.py` as the CLI entry point and keep the existing CLI behavior while adding web delivery. | User; PDF pp. 47, 56; Starter `main.py` |

## 8. Non-functional requirements

| ID | Requirement | Authority |
| --- | --- | --- |
| NFR-001 | Run on Python `>=3.11`, preserving `pyproject.toml` and instructor public interfaces. | Starter `pyproject.toml`; User |
| NFR-002 | Use uv, local `.venv`, `uv.lock`, `uv sync`, `uv add`/`uv add --dev`, and `uv run`; track lockfile, exclude environment/generated files. | PDF pp. 3–7, 50, 58; User |
| NFR-003 | Preserve all instructor tests and pass the 35 cases; use pytest for new focused unit/integration tests and the full suite. | PDF pp. 46, 57–58; User |
| NFR-004 | Use Ruff and pass configured lint checks. | User |
| NFR-005 | Keep async waiting nonblocking where possible; use TaskGroup, timeout, shared client and semaphore as required, without blocking the web event loop with synchronous database/hash work. | PDF pp. 35–44, 54–55; User |
| NFR-006 | Log normal operations and failures usefully, without secrets; bad input must not crash CLI processing. | PDF pp. 26–27, 47, 58 |
| NFR-007 | Keep code understandable enough to explain any function selected by the instructor; retain documented Python concepts. | PDF pp. 49, 58 |
| NFR-008 | English web interface is responsive, accessible, visually polished, and has no fake data or dead controls. | User |
| NFR-009 | Keep business logic separate from HTTP handlers/templates and reuse existing domain/database abstractions. | User; constitution |
| NFR-010 | README documents reproducible setup and run; hand-in includes GitHub link and short full-order video/screenshots; `.env` stays untracked. | PDF p. 58; User |

## 9. Business rules

| ID | Rule | Authority |
| --- | --- | --- |
| BR-001 | Password length is at least eight characters; usernames are unique; credentials fail without identifying which field was wrong. | PDF p. 52 |
| BR-002 | Menu and prices are persisted; starter seeds chai Rs 80, naan Rs 40, karahi Rs 1200, biryani Rs 350. | PDF pp. 47, 53; Starter `database.py` |
| BR-003 | Each order selects one known dish and integer quantity from 1 through 20; total equals price × quantity. | PDF p. 53 |
| BR-004 | Only the owning user's orders appear in `my-orders`/own-order view. | PDF p. 53 |
| BR-005 | Status advances `placed → paid → cooked → delivered`; exhausted payment failure produces `failed`; each transition is saved. | PDF pp. 48, 55 |
| BR-006 | At most `STOVES` orders cook simultaneously; default is two. | PDF pp. 43, 48, 55; Starter `.env.example` |
| BR-007 | Payment timeout defaults to two seconds and retries total three attempts; simulated service does not move real money. | PDF pp. 48, 54; Starter `README.md` |
| BR-008 | Precipitation above zero gives 50 minutes; zero or unavailable weather gives 30 minutes. | PDF pp. 47–48, 54 |
| BR-009 | Revenue and best seller derive only from delivered orders; total count and status counts include all orders. | PDF pp. 47, 56; Starter `report.py`; T7 |
| BR-010 | CLI order, my-orders, cook and report require login; menu remains publicly callable in the starter. | PDF p. 56; Starter `app.py` |

## 10. User stories

| ID | Story | Linked requirements |
| --- | --- | --- |
| US-001 | As a customer, I can register and log in so my orders belong to me. | FR-003, FR-004 |
| US-002 | As a customer, I can view current dishes and prices before ordering. | FR-005, FR-014, FR-017 |
| US-003 | As a customer, I can order a known dish in an allowed quantity and see its total. | FR-006, FR-014, FR-017 |
| US-004 | As a customer, I can see only my own orders and their saved statuses. | FR-007, FR-014, FR-017 |
| US-005 | As a logged-in CLI operator, I can process waiting orders and see outcomes and an estimated delivery time. | FR-009–FR-012, FR-014 |
| US-006 | As a logged-in CLI operator, I can view and save the sales report. | FR-013, FR-014 |
| US-007 | As a web user, I can use the approved browser interface for the same documented flows. | FR-017, UI-001–UI-005 |

## 11. Acceptance criteria

| ID | Given / When / Then | Covers |
| --- | --- | --- |
| AC-001 | **Given** a fresh database, **when** tables are created, **then** the four starter dishes exist once and have the specified stored values. | FR-001, BR-002 |
| AC-002 | **Given** an open database context, **when** work succeeds, **then** changes persist and the connection closes; **when** work raises, **then** changes roll back, the error propagates and it closes. | FR-002 |
| AC-003 | **Given** a unique username and password of at least eight characters, **when** registration completes, **then** login succeeds and the database contains an Argon2 hash without plaintext. | FR-003, BR-001 |
| AC-004 | **Given** a duplicate username or short password, **when** registration runs, **then** the documented domain error occurs and no invalid account is saved. | FR-003 |
| AC-005 | **Given** an unknown username or wrong password, **when** login runs, **then** both produce the same `LoginFailed` message; SQL-like input cannot bypass authentication. | FR-004 |
| AC-006 | **Given** menu rows, **when** the menu is read, **then** each dish is keyed by name with its stored price and cook duration. | FR-005 |
| AC-007 | **Given** a known dish and quantity 1–20, **when** an order is placed, **then** it is persisted as `placed` with total price × quantity and returned with an ID. | FR-006 |
| AC-008 | **Given** an unknown dish, nonnumeric CLI quantity or quantity outside 1–20, **when** ordering is attempted, **then** a friendly error appears and no order is inserted. | FR-006, FR-015 |
| AC-009 | **Given** orders for two users, **when** one user's orders are requested, **then** no other user's order is returned; a status change is visible on a later read. | FR-007, BR-004 |
| AC-010 | **Given** an async function, **when** the timer wraps it, **then** it preserves the result/name and logs duration; **given** a configured retry error, **when** failures continue, **then** only that error is retried at most the configured attempts. | FR-008 |
| AC-011 | **Given** payment connection failures or a call exceeding configured timeout, **when** payment is taken, **then** `PaymentFailed` is raised after up to three attempts. | FR-009 |
| AC-012 | **Given** precipitation 0, above 0, or a failed/malformed weather response, **when** delivery minutes are requested, **then** the result is 30, 50, or 30 respectively and failure is warned in the log. | FR-010 |
| AC-013 | **Given** several placed orders and two stoves, **when** cooking runs, **then** at most two cook concurrently, successful orders reach persisted `delivered`, and a failed payment marks only its order `failed`. | FR-011, FR-012 |
| AC-014 | **Given** delivered and failed orders, **when** the report is built and saved, **then** all statuses are counted but only delivered totals contribute to revenue/best seller, and JSON reload matches the report. | FR-013, BR-009 |
| AC-015 | **Given** a CLI session without login, **when** order/my-orders/cook/report is requested, **then** login is required; **given** malformed or unknown commands, **when** handled, **then** a string response is returned without terminating the loop. | FR-014, FR-015 |
| AC-016 | **Given** the approved web flow, **when** a browser user views and submits its forms, **then** pages display real domain data/results and enforce the same documented validation and own-order boundary. Exact routes/session behavior await UI/technical approval. | FR-017, UI-001–UI-005 |
| AC-017 | **Given** a clean environment, **when** approved setup and verification commands are run, **then** uv resolves from `pyproject.toml`/`uv.lock`, all 35 instructor cases and added tests pass, Ruff passes, and README instructions reproduce the run. | NFR-001–NFR-004, NFR-010 |
| AC-018 | **Given** completed CLI and web delivery, **when** inspected at mobile/desktop widths and with keyboard only, **then** all approved actions work, inputs are labeled, errors are perceivable, and no fabricated content or dead controls appear. | NFR-008, UI-001–UI-005 |

## 12. Data requirements

SQLite is required by the instructor starter (PDF p. 50; Starter `database.py`). `users`: integer ID, unique non-null username, non-null password hash. `menu`: name primary key, integer price in rupees, real cook duration in seconds. `orders`: integer ID, user ID, dish name, integer quantity, integer total, text status defaulting to `placed`; references users/menu in the starter schema. `User`, `Dish`, and `Order` are existing dataclasses. Report JSON has keys `orders`, `by_status`, `revenue`, `best_seller` (PDF p. 47; Starter `report.py`). Config values: `DB_PATH`, `LOG_FILE`, `WEATHER_URL`, `STOVES`, `PAYMENT_TIMEOUT` (Starter `.env.example`). Weather input is current precipitation for Karachi; no weather history is required (PDF pp. 44, 54). No customer address, rider identity, card details or inventory data is specified.

## 13. Application workflows

1. **Setup:** uv environment → `.env` from example → create tables/seed menu → run CLI (PDF pp. 50, 58).
2. **Account:** register with hidden password input → hash/persist → login verifies hash → session records user (PDF pp. 47, 52; Starter `app.py`).
3. **Order:** read menu → validate known dish/quantity → compute total → insert `placed` → show own orders (PDF pp. 47–48, 53).
4. **Kitchen:** query `placed` → concurrently estimate weather and process payments/cooking → retry failed payments → save statuses → report results and estimate (PDF pp. 48, 54–55).
5. **Report:** iterate orders → count statuses → sum delivered revenue and rank delivered dishes → save JSON and display summary (PDF pp. 47, 56).
6. **Web presentation:** render the same domain information/actions through approved HTML pages; route/session details remain for clarification (User; PDF p. 59).

## 14. Error scenarios and 15. edge cases

- Short password, duplicate username, unknown user, wrong password and SQL-like usernames must be handled without exposing which credential failed or persisting plaintext (PDF pp. 31–33, 52; T3).
- Unknown dish, quantity 0/-1/21, nonnumeric quantity, missing command arguments and unknown command must yield a domain/friendly response without corrupting data or crashing CLI (PDF pp. 47, 53, 56, 58; T4, T7).
- Payment timeout or connection failure becomes `PaymentFailed` after retries; one failed order does not stop other orders (PDF pp. 48, 54–55; T5–T6).
- HTTP error, missing precipitation or unavailable weather produces warning and normal 30-minute estimate (PDF pp. 48, 54; T5).
- Empty order set yields zero counts/revenue and `best_seller = None` per starter TODO; no invented sale appears (Starter `report.py`).
- At quantity boundaries 1 and 20, orders are valid; 0 and 21 are invalid (PDF p. 53). The report tie-break for equally popular dishes is unspecified.
- Re-running table creation must not duplicate menu seed rows (Starter `INSERT OR IGNORE`; T1). A partially failed transaction must roll back (PDF p. 50; T1).

## 16. Security requirements

Use Argon2, parameterized SQL, equal bad-login messaging, input validation and `.env` exclusion (PDF pp. 31–33, 52–53, 58). Do not log passwords, keys or tokens (PDF p. 27). Show only a user's own orders (PDF p. 53). Web delivery must use per-client identity, appropriate authorization, safe Jinja2 escaping and CSRF protection for state-changing forms (User; constitution). The precise session mechanism, expiration and access rule for web cook/report need clarification; no staff role is presumed.

## 17. Accessibility and UI requirements

| ID | Requirement | Authority |
| --- | --- | --- |
| UI-001 | Render English-language pages for only approved, real domain flows. | User |
| UI-002 | Use semantic HTML5, labeled form controls, keyboard-accessible actions and perceivable validation/error feedback. | User |
| UI-003 | Use responsive CSS3 layouts at mobile and desktop widths with readable contrast and clear visual hierarchy. | User |
| UI-004 | Use vanilla JavaScript only as an enhancement; core documented actions remain functional through server-rendered forms. | User; architecture constraint |
| UI-005 | Display actual menu prices, own order status, processing result/estimate and report values; omit fake statistics, reviews and dead controls. | User; PDF pp. 47–48 |

## 18. Technical constraints

Preserve existing Python modules, signatures, seven milestone test modules and `main.py` (User; PDF pp. 49–58). Use Python `>=3.11`, SQLite, Argon2, `httpx2`, `python-dotenv`, `asyncio` TaskGroup/semaphore/timeout, uv, pytest, Ruff, FastAPI, Jinja2, HTML5, CSS3 and vanilla JavaScript (PDF pp. 3–7, 31, 44, 49–55; Starter; User). Do not replace the starter with an ORM or a separate business backend. Dependency installation and application implementation await approved plan/tasks.

## 19. Assumptions, dependencies and clarification queue

Dependency on Open-Meteo is optional at runtime because fallback is required; the payment company is a local simulation (PDF pp. 48, 54; Starter). The web layer depends on completing shared domain functions. Open decisions: browser session persistence/expiry and logout; web cook/report access versus owner narrative; exact routes and form/error contracts; SQLite foreign-key enforcement; report tie-break; deterministic payment demonstrations; delivery-estimate wording. These are documented in `docs/assumptions.md` and must be resolved in the **Clarification** phase before affected implementation. No decision in this list is silently presumed.

## 20. Measurable success criteria

All FR/BR/NFR/UI requirements have mapped acceptance evidence; all 35 untouched instructor cases pass; added approved tests pass; `uv run ruff check` passes after Ruff is configured; the CLI end-to-end scenario completes; approved web flows work with real data at mobile/desktop sizes and keyboard only; no tracked `.env`/secrets or fake UI content exists; README and lockfile support reproducible uv setup (PDF pp. 57–58; User). Report actual verification results only. This draft does not claim any test has run.
