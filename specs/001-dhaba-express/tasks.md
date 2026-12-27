# Dhaba Express implementation tasks

**Status:** Original draft task breakdown, followed by user-authorized implementation and review progress notes below. Completion checkboxes remain governed by the listed acceptance and verification gates. C-101/C-102 are approved by the user's latest web instruction; C-103 remains open. `PDF p.N` refers to the instructor PDF. **[P]** marks tasks safe to run in parallel after their listed dependencies, provided people/agents do not edit the same files. Tests named `tests/test_web_*.py` and `tests/test_domain_extra.py` were proposed; actual added review checks include `tests/test_web_public.py`, `tests/test_web_workflows.py`, and `tests/test_domain_review.py`. Instructor files `tests/test_1_database.py` through `tests/test_7_app.py` are never edited.

For implementation tasks, write or select a failing test for the acceptance criterion, make the smallest change, then rerun the listed tests. Verification commands are planned, not executed. The early baseline is expected to fail because `connect()` is incomplete; record the failure rather than marking it green.

**Core implementation progress (2026-12-26):** The user explicitly authorized core work. Code for T002, T004–T006, T008–T017, T019–T021 was added, but the checkboxes remain open because `uv sync` cannot reach PyPI and `uv run pytest` cannot collect tests. T018 `build_report` is still blocked by clarification C-103. See `docs/core-verification.md` for the exact checks and limitations.

**Web integration progress (2026-12-26):** The user explicitly authorized FastAPI work. T022 app startup/static/OpenAPI foundation and public GET portions of T024/T027 were added in `dhaba/web.py`, minimal Jinja2 templates, local CSS and `tests/test_web_public.py`. A system-Python TestClient smoke check passed, but uv tests/startup are blocked by the missing offline package cache. C-101/C-102 remain open, so protected/mutating web routes are not implemented. T022/T024/T027 stay unchecked. See `docs/web-integration-verification.md`.

**Frontend progress (2026-12-26):** The user authorized the Modern Heritage Dhaba frontend. The public portions of T027–T030 now include inherited Home/Menu templates, a shared dish card, responsive CSS, optional mobile-navigation JavaScript, and five original food compositions with ten local WebP exports. Home and Menu read actual menu rows. Three public integration checks passed under system Python, and a live Uvicorn server returned HTTP 200 for pages and sampled assets. The task checkboxes remain open: browser viewport/keyboard review, self-hosted licensed fonts/Lucide assets, uv pytest/Ruff, and C-101/C-102/C-103-dependent routes are outstanding. See `docs/frontend-verification.md`.

**UI/UX review (2026-12-26):** A live source/HTTP audit found and corrected Menu heading order and added an approved HTML 404 state. Four focused system-Python checks pass. Chrome/Edge headless could not render because the sandbox denied browser process operations; requested viewport screenshots and browser console checks remain unverified. The uv startup/test commands still fail dependency resolution. Keep T029/T032/T033 unchecked; see `docs/ui-ux-review.md`.

**Final review (2026-12-26):** All 33 completion checkboxes were inspected: 0 checked, 33 open. Required uv Pytest/Ruff commands exited before execution because PyPI is unreachable; `uv.lock` remains absent. Five public web checks passed through system-Python TestClient function execution. Six added domain `unittest` checks ran: 5 passed and 1 errored at `build_report()`; the instructor 35-case suite did not collect. A deterministic CLI flow reaches delivery but fails at report. Logging initialization, weather warning secrecy and zero-stove failure were corrected and rechecked; `httpx` was declared as a dev dependency using `uv add --dev --frozen`. No task is marked complete from code presence alone. See `docs/final-test-report.md`, `docs/security-review.md`, and `docs/requirement-coverage.md`.

**Current verification (2026-12-27):** `uv sync --locked --offline` succeeds from the resolved `uv.lock`; `uv run pytest -q` passes 53/53 cases, including all 35 untouched instructor cases and a deterministic full CLI workflow. `uv run ruff check .` and `uv run ruff format --check .` pass. T001–T017, T019–T022 meet their stated acceptance checks and are checked below. T018 remains open for C-103 ranking/tie approval; T023–T026 and dependent frontend integration remain gated by C-101/C-102/C-103. Earlier progress notes remain as historical records.

**Web completion progress (2026-12-27):** The user approved C-101/C-102. `GET/POST /register`, `GET/POST /login`, `POST /logout`, `GET/POST /orders`, `GET /kitchen`, `POST /kitchen/process`, and `GET/POST /report` are implemented over the existing domain modules. Signed per-client cookies, expiry, CSRF, ownership, validation, empty states, report JSON and safe errors are covered by web integration tests. `uv run pytest -v` passes 63/63 cases; project-wide Ruff checks pass. T023–T025 are checked. T018/T026 remain open for C-103; T027–T033 retain unmet visual/asset/browser/hand-in gates.

## Phase 1 — uv environment and baseline

### T001 Resolve environment and record baseline

- [x] Complete

- **Environment-phase status (2026-12-26):** uv 0.12.1 created `.venv` with Python 3.13.7. `uv sync`/`uv run pytest -v` are blocked before resolution because PyPI is unreachable and `argon2-cffi` is absent from the offline cache. No `uv.lock` or collected test result exists. See `docs/baseline-test-report.md`; leave this task unchecked.

- **Requirements:** NFR-001, NFR-002, NFR-003; PDF pp. 3–7, 50, 57.
- **Description:** Preserve existing `pyproject.toml`; run `uv sync` to create `.venv`/`uv.lock`, confirm Python `>=3.11`, record initial instructor-suite failures without changing tests. Ensure lockfile is intended for Git and `.venv`/`.env` are ignored.
- **Targets:** `pyproject.toml` (inspect/preserve), `uv.lock` (generated), `.gitignore` (minimal additions only if needed), `docs/verification.md` (new record).
- **Dependencies:** Approval and analysis gate. **Parallel:** No; establishes baseline.
- **Acceptance:** `uv.lock` exists, local `.venv` exists and is ignored, existing dependencies remain, baseline command/result is recorded honestly.
- **Verify:** `uv sync`; `uv run python --version`; `uv run pytest`; `git status --short` where Git metadata exists.
- **Required tests:** All instructor tests as baseline; failure is expected and recorded, not a completion pass.

## Phase 2 — database and models (instructor milestone 1)

### T002 Implement transactional database connection

- [x] Complete

- **Requirements:** FR-002, NFR-007; AC-002; PDF p. 50.
- **Description:** Complete `connect()` with `sqlite3.Row`, commit, rollback/re-raise and close. Keep signature/contextmanager and `create_tables()` intact.
- **Targets:** `dhaba/database.py`.
- **Dependencies:** T001. **Parallel:** No; all later DB tests depend on it.
- **Acceptance:** Success persists, failure undoes changes, every exit closes the connection.
- **Verify:** `uv run pytest tests/test_1_database.py -x`.
- **Required tests:** Existing `test_1_database.py`; add focused connection test only for an uncovered failure mode if needed.

### T003 Verify schema, menu seed and model compatibility

- [x] Complete

- **Requirements:** FR-001, FR-005, BR-002, NFR-001; AC-001; PDF pp. 49–50, 53.
- **Description:** Verify existing users/menu/orders tables, seeded four dishes, repeated creation behavior and unchanged `User`/`Dish`/`Order` signatures. Resolve C-202 before any FK pragma/schema change; baseline does not require migration.
- **Targets:** `dhaba/database.py`, `dhaba/models.py` (preserve), `tests/test_domain_extra.py` (new if repeat-seed coverage needed).
- **Dependencies:** T002. **Parallel:** No with T002.
- **Acceptance:** Four seeded rows remain once; all instructor models and test expectations remain valid.
- **Verify:** `uv run pytest tests/test_1_database.py -x`; `uv run pytest tests/test_domain_extra.py -k seed` if added.
- **Required tests:** Existing milestone 1; repeat-seed test if not otherwise covered.

**Checkpoint M1:** `uv run pytest tests/test_1_database.py` passes before milestone 2.

## Phase 3 — decorators, errors, configuration and logging (milestone 2)

### T004 Register command handlers

- [x] Complete

- **Requirements:** FR-008; AC-010; PDF p. 51.
- **Description:** Complete `command(name)` so it stores and returns the original function.
- **Targets:** `dhaba/decorators.py`.
- **Dependencies:** T002. **Parallel:** No with T005/T006 (same file).
- **Acceptance:** Registry lookup returns the original callable and calling it is unchanged.
- **Verify:** `uv run pytest tests/test_2_decorators.py -k command -x`.
- **Required tests:** Existing command test.

### T005 Implement async timing decorator

- [x] Complete

- **Requirements:** FR-008, NFR-006; AC-010; PDF pp. 21, 51.
- **Description:** Preserve wrapped function metadata/results; log elapsed time even on exception.
- **Targets:** `dhaba/decorators.py`, `tests/test_domain_extra.py` (failure-log coverage).
- **Dependencies:** T004. **Parallel:** No; same file.
- **Acceptance:** Name/result preserved and success/failure both produce duration log.
- **Verify:** `uv run pytest tests/test_2_decorators.py -k timer -x`; `uv run pytest tests/test_domain_extra.py -k timer` if added.
- **Required tests:** Existing timer test plus failure-path test.

### T006 Implement targeted async retry

- [x] Complete

- **Requirements:** FR-008, FR-009; AC-010; PDF pp. 51, 54.
- **Description:** Retry only configured exception up to `times`, log each failure, stop on success, re-raise last matching failure.
- **Targets:** `dhaba/decorators.py`.
- **Dependencies:** T005. **Parallel:** No; same file.
- **Acceptance:** Three instructor retry scenarios pass; unrelated error is attempted once.
- **Verify:** `uv run pytest tests/test_2_decorators.py -x`.
- **Required tests:** Existing milestone 2 tests.

### T007 Verify ready error/config/logging modules

- [x] Complete

- **Requirements:** FR-015, FR-016, NFR-006, BR-001; PDF pp. 14, 26–27, 49, 58.
- **Description:** Confirm `DhabaError` hierarchy, `.env` defaults, rotating file logging and no secret logging; make only evidence-backed corrections. Do not alter instructor public messages without a requirement.
- **Targets:** `dhaba/errors.py`, `dhaba/config.py`, `dhaba/logs.py`, `tests/test_domain_extra.py` (new focused checks if needed).
- **Dependencies:** T001. **Parallel:** **[P]** with T004–T006; separate files.
- **Acceptance:** Existing defaults and public exception shapes remain; logs do not include credentials.
- **Verify:** `uv run pytest tests/test_domain_extra.py -k 'config or logging or error'` if added; `uv run pytest tests/test_2_decorators.py`.
- **Required tests:** New focused checks for any actual modification; instructor milestone 2 regression.

**Checkpoint M2:** `uv run pytest tests/test_2_decorators.py` passes; do not edit instructor tests.

## Phase 4 — accounts (milestone 3)

### T008 Register with Argon2 and safe SQL

- [x] Complete

- **Requirements:** FR-003, BR-001, NFR-006; AC-003/004; PDF pp. 31–33, 52.
- **Description:** Validate minimum eight-character password, hash with existing hasher, parameterize insert, translate duplicate-username integrity error, return `User`.
- **Targets:** `dhaba/accounts.py`.
- **Dependencies:** T002. **Parallel:** No with T009 (same file).
- **Acceptance:** Stored hash begins Argon2id, contains no plaintext; short/duplicate registrations fail as specified.
- **Verify:** `uv run pytest tests/test_3_accounts.py -k 'password or name or register' -x`.
- **Required tests:** Existing registration/hash/duplicate/short-password tests.

### T009 Authenticate without credential disclosure

- [x] Complete

- **Requirements:** FR-004, BR-001; AC-005; PDF pp. 32, 52.
- **Description:** Parameterized lookup, Argon2 verification, same `LoginFailed` for unknown user/wrong password, return `User`.
- **Targets:** `dhaba/accounts.py`.
- **Dependencies:** T008. **Parallel:** No.
- **Acceptance:** Round trip succeeds; SQL-like username does not authenticate; failure wording is identical.
- **Verify:** `uv run pytest tests/test_3_accounts.py -x`.
- **Required tests:** All existing milestone 3 tests.

**Checkpoint M3:** `uv run pytest tests/test_3_accounts.py` passes.

## Phase 5 — menu and orders (milestone 4)

### T010 Read persisted menu as Dish mapping

- [x] Complete

- **Requirements:** FR-005, BR-002; AC-006; PDF p. 53.
- **Description:** Complete `get_menu()` from SQLite rows; key by name and preserve stored price/cook duration.
- **Targets:** `dhaba/orders.py`, `tests/test_domain_extra.py` (direct mapping test).
- **Dependencies:** T002/T003. **Parallel:** No with T011–T013 (same file).
- **Acceptance:** Four seed dishes map to correct `Dish` values and a valid new menu row is reflected.
- **Verify:** `uv run pytest tests/test_domain_extra.py -k menu -x`; `uv run pytest tests/test_4_orders.py -x` (may still fail later placeholders).
- **Required tests:** New direct menu mapping test; existing milestone 4 as progression evidence.

### T011 Validate and persist one-dish orders

- [x] Complete

- **Requirements:** FR-006, BR-003; AC-007/008; PDF pp. 47, 53.
- **Description:** Reject unknown dish and quantity outside 1–20 with `BadOrder`; calculate total, parameterize insert, log and return placed `Order`.
- **Targets:** `dhaba/orders.py`.
- **Dependencies:** T009/T010. **Parallel:** No.
- **Acceptance:** Valid boundary quantities persist correct total/status; invalid attempts insert nothing.
- **Verify:** `uv run pytest tests/test_4_orders.py -k 'total or dish or quantity' -x`.
- **Required tests:** Existing total/unknown/three quantity cases; add 1/20 boundary test if needed.

### T012 Scope order listing and filter by status

- [x] Complete

- **Requirements:** FR-007, BR-004; AC-009; PDF pp. 48, 53, 55.
- **Description:** Complete `orders_of(user)` using user ID and `orders_with_status(status)` using parameterized filter.
- **Targets:** `dhaba/orders.py`, `tests/test_domain_extra.py` (status filter).
- **Dependencies:** T011. **Parallel:** No.
- **Acceptance:** Users never see each other's orders; status filter returns only requested rows.
- **Verify:** `uv run pytest tests/test_4_orders.py -k users -x`; `uv run pytest tests/test_domain_extra.py -k status_filter`.
- **Required tests:** Existing own-orders case; new direct status-filter test.

### T013 Persist status and stream all orders

- [x] Complete

- **Requirements:** FR-007, BR-005; AC-009; PDF pp. 30, 48, 53, 55.
- **Description:** Complete `set_status` for object and row; complete `all_orders` as generator yielding `Order` values without loading all rows first.
- **Targets:** `dhaba/orders.py`, `tests/test_domain_extra.py` (generator/stream check).
- **Dependencies:** T012. **Parallel:** No.
- **Acceptance:** Later read reflects updated status; report can consume iterator; instructor signatures intact.
- **Verify:** `uv run pytest tests/test_4_orders.py -x`; `uv run pytest tests/test_domain_extra.py -k all_orders`.
- **Required tests:** Existing status test and added streaming behavior check.

**Checkpoint M4:** `uv run pytest tests/test_4_orders.py` passes.

## Phase 6 — payment and weather services (milestone 5)

### T014 Enforce simulated payment timeout and retry

- [x] Complete

- **Requirements:** FR-009, BR-007; AC-011; PDF pp. 48, 54.
- **Description:** Complete `take_payment` around existing fake company, configured timeout, `PaymentFailed` conversion and existing retry decorator. Do not add real payment.
- **Targets:** `dhaba/services.py`.
- **Dependencies:** T006. **Parallel:** No with T015 (same file).
- **Acceptance:** Connection failures attempt three times; slow call times out; success returns normally.
- **Verify:** `uv run pytest tests/test_5_services.py -k payment -x`.
- **Required tests:** Existing payment/timeout cases and a controlled success case if missing.

### T015 Fetch weather with safe fallback

- [x] Complete

- **Requirements:** FR-010, BR-008, NFR-006; AC-012; PDF pp. 44, 48, 54.
- **Description:** Use supplied `httpx2.AsyncClient`, configured URL and Karachi params; check response; return 50 on precipitation >0 else 30; catch API/malformed failures, log warning, return 30.
- **Targets:** `dhaba/services.py`, `tests/test_domain_extra.py` (warning/network/JSON tests).
- **Dependencies:** T014. **Parallel:** No; same file.
- **Acceptance:** Four instructor weather cases and warning/fallback checks pass without live network.
- **Verify:** `uv run pytest tests/test_5_services.py -x`; `uv run pytest tests/test_domain_extra.py -k weather`.
- **Required tests:** Existing parametrized weather cases; new warning/failure coverage.

**Checkpoint M5:** `uv run pytest tests/test_5_services.py` passes.

## Phase 7 — kitchen concurrency (milestone 6)

### T016 Process one order through documented statuses

- [x] Complete

- **Requirements:** FR-011, FR-012, BR-005/006; AC-013; PDF pp. 48, 55.
- **Description:** Complete `process_order`: pay, mark `paid`, acquire stove for dish cook time, mark `cooked`, wait 0.2 seconds, mark `delivered`; catch `PaymentFailed`, log and mark only that order `failed`.
- **Targets:** `dhaba/kitchen.py`, `tests/test_domain_extra.py` (transition/failure test if needed).
- **Dependencies:** T013/T014. **Parallel:** No with T017 (same file).
- **Acceptance:** Stored path and failure branch match diagram; stove released on exit.
- **Verify:** `uv run pytest tests/test_domain_extra.py -k process_order` if added; `uv run pytest tests/test_6_kitchen.py -x` (progression).
- **Required tests:** New direct transition test if instructor suite does not expose intermediate states; existing milestone 6 progression.

### T017 Process all placed orders and weather concurrently

- [x] Complete

- **Requirements:** FR-010–FR-012, BR-006; AC-013; PDF pp. 41–43, 55.
- **Description:** Query placed orders/menu, create one semaphore/client/TaskGroup, start one weather task and one task per order, return updated order list and estimate.
- **Targets:** `dhaba/kitchen.py`.
- **Dependencies:** T015/T016. **Parallel:** No.
- **Acceptance:** All successful orders deliver; at most two stoves cook simultaneously by timing test; one failed payment does not stop another.
- **Verify:** `uv run pytest tests/test_6_kitchen.py -x`.
- **Required tests:** All existing milestone 6 cases; add no-waiting case if needed for UI.

**Checkpoint M6:** `uv run pytest tests/test_6_kitchen.py` passes.

## Phase 8 — reporting and CLI integration (milestone 7)

### T018 Build report from order iterable

- [ ] Complete

- **Requirements:** FR-013, BR-009; AC-014; PDF pp. 47, 56.
- **Description:** Count all orders/statuses and delivered-only revenue/dishes; return four required keys. Implement best-seller ranking only after C-103 is approved; preserve `None` when no delivered sales.
- **Targets:** `dhaba/report.py`, `tests/test_domain_extra.py` (empty/status/ranking cases).
- **Dependencies:** T013 and **C-103 approval**. **Parallel:** **[P]** with T020 after dependencies; separate files.
- **Acceptance:** Delivered-only revenue, status counts, empty case and approved tie/quantity rule pass.
- **Verify:** `uv run pytest tests/test_7_app.py -k report -x`; `uv run pytest tests/test_domain_extra.py -k report`.
- **Required tests:** Existing report case; new empty/count/ranking tests.
- **Verification progress (2026-12-27):** `build_report` now counts every status and includes only delivered totals in revenue. The two named regression tests and the full 53-case suite pass under `uv run pytest`. Empty-report and non-delivered-status checks pass. Completion remains open because C-103 has not approved a best-seller ranking and tie rule.

### T019 Save report as JSON

- [x] Complete

- **Requirements:** FR-013; AC-014; PDF pp. 47, 56.
- **Description:** Complete `save_report` using `with` and JSON; default path remains `report.json`.
- **Targets:** `dhaba/report.py`.
- **Dependencies:** T018. **Parallel:** No with T018 (same file).
- **Acceptance:** Reloaded JSON equals input report; file closes; generated file remains ignored.
- **Verify:** `uv run pytest tests/test_7_app.py -k report -x`.
- **Required tests:** Existing report JSON round-trip.

### T020 Complete order and own-orders CLI commands

- [x] Complete

- **Requirements:** FR-014/015, BR-010; AC-008/015; PDF pp. 47, 56.
- **Description:** Require CLI user, parse quantity text, call shared order functions, show order ID/dish/total and only own order lines; preserve `handle` error boundary.
- **Targets:** `dhaba/app.py`, `tests/test_domain_extra.py` (extra login/format checks).
- **Dependencies:** T011–T013 and T004. **Parallel:** **[P]** with T018/T019; separate files.
- **Acceptance:** Signed-out order/own-orders require login; valid order returns total and own list; malformed input returns string.
- **Verify:** `uv run pytest tests/test_7_app.py -k 'ordering or order_from or wrong_input' -x`.
- **Required tests:** Existing CLI order/input cases; new own-orders login gate.

### T021 Complete cook and report CLI commands

- [x] Complete

- **Requirements:** FR-014/015/018, BR-010; AC-015; PDF pp. 47, 56.
- **Description:** Require login; invoke `process_all` and report build/save; present processed status/estimate and report fields in readable text; retain `main.py` and CLI loop.
- **Targets:** `dhaba/app.py`, `tests/test_domain_extra.py` (command gate/output checks).
- **Dependencies:** T017/T019/T020. **Parallel:** No; same file as T020.
- **Acceptance:** Full CLI workflow works, no unauthenticated cook/report, known bad input stays friendly.
- **Verify:** `uv run pytest tests/test_7_app.py -x`; `uv run pytest tests/test_domain_extra.py -k 'cli_cook or cli_report or login_gate'`; `uv run pytest`.
- **Required tests:** All milestone 7 cases plus direct cook/report command checks.

**Checkpoint M7:** All 35 instructor cases pass with `uv run pytest`; record result before web work.

## Phase 9 — FastAPI foundation and browser security

### T022 Add approved web dependencies and app shell

- [x] Complete

- **Environment-phase status (2026-12-26):** `fastapi`, `jinja2`, `python-multipart`, `uvicorn` and dev `ruff` were declared in `pyproject.toml` through `uv add --frozen` because dependency resolution was blocked. They are not installed or locked. App shell work remains outside this environment phase; leave this task unchecked.

- **Requirements:** FR-017/018, NFR-001/002/009; AC-016/017; PDF p. 59, User.
- **Description:** Add `fastapi`, `jinja2`, `python-multipart`, `uvicorn` with uv and Ruff as a dev dependency; create FastAPI app, lifespan table/log setup, template/static mounts; keep CLI entry point. Add TestClient dependency only if resolved versions require it.
- **Targets:** `pyproject.toml`, `uv.lock`, `dhaba/web.py` (new), `tests/test_web_routes.py` (new).
- **Dependencies:** M7 and approved plan/contracts. **Parallel:** No; web foundation.
- **Acceptance:** App imports/starts, tables initialized once, static/template paths resolve, CLI still runs.
- **Verify:** `uv add fastapi jinja2 python-multipart uvicorn`; `uv add --dev ruff`; `uv sync`; `uv run pytest tests/test_web_routes.py -k startup -x`; `uv run pytest`.
- **Required tests:** New startup/static smoke tests; full instructor regression.

### T023 Implement approved browser identity and CSRF boundary

- [x] Complete

- **Requirements:** FR-017, BR-004/010, NFR-008; AC-016; security; User.
- **Description:** Implement per-client session mechanism chosen in C-102, server-side user lookup and CSRF verification for all POST forms. Add approved secret configuration and logout only if C-102 approves it. No process-global `Session` reuse.
- **Targets:** `dhaba/web_auth.py` (new or section of `web.py`), `dhaba/config.py`/`.env.example` (minimal approved additions), `tests/test_web_security.py` (new).
- **Dependencies:** T022 and **C-102 approval**. **Parallel:** No with auth routes.
- **Acceptance:** Two clients cannot exchange identities; tampered/expired session and absent/wrong CSRF cannot mutate state; secrets are not exposed.
- **Verify:** `uv run pytest tests/test_web_security.py -x`.
- **Required tests:** New cookie/session isolation, expiry/tamper, CSRF and protected-route tests.

### T024 Build public and account HTML routes

- [x] Complete

- **Requirements:** FR-003–FR-005/017, UI-001/002; AC-003–AC-006/016; User.
- **Description:** Add Home/Menu/Register/Login GET/POST routes that call existing domain functions; use safe form parsing and generic login error. Exact redirect/status policy follows approved web contract.
- **Targets:** `dhaba/web.py`, optional `dhaba/web_schemas.py`, `tests/test_web_routes.py`.
- **Dependencies:** T023 and approved C-201 route outcomes. **Parallel:** No with T025 if editing same route file.
- **Acceptance:** Real menu values render; registration/login work for separate clients; bad credentials stay indistinguishable; no password hash in response.
- **Verify:** `uv run pytest tests/test_web_routes.py -k 'home or menu or register or login' -x`.
- **Required tests:** New route/form/validation tests; instructor account regression.

### T025 Build order and own-order HTML routes

- [x] Complete

- **Requirements:** FR-006/007/017, BR-003/004; AC-007–AC-009/016; User.
- **Description:** Add authenticated single-dish order POST and own-orders GET; reuse `orders.py`, enforce CSRF and identity, map `BadOrder` to form feedback.
- **Targets:** `dhaba/web.py`, `tests/test_web_routes.py`, `tests/test_web_security.py`.
- **Dependencies:** T024. **Parallel:** No if same route/test files.
- **Acceptance:** Valid order persisted and shown; invalid order not inserted; each client sees only its own rows.
- **Verify:** `uv run pytest tests/test_web_routes.py -k order -x`; `uv run pytest tests/test_web_security.py -x`.
- **Required tests:** New order/ownership/invalid-input/CSRF tests; instructor milestone 4 regression.

### T026 Build conditional kitchen and report routes

- [ ] Complete

- **Requirements:** FR-010–FR-013/017, UI-005; AC-013/014/016; User.
- **Description:** Add operations GET/POST routes only with C-101 authorization decision and C-103 report rule; call shared kitchen/report functions, enforce CSRF, show actual results. Do not introduce staff role unless explicitly approved as an enhancement.
- **Targets:** `dhaba/web.py`, `tests/test_web_routes.py`, `tests/test_web_security.py`.
- **Dependencies:** T025 and **C-101/C-103 approval**. **Parallel:** No with other route edits.
- **Acceptance:** Unauthorized access blocked per approved rule; actual processing/estimate and report/JSON output shown; no global data leak outside approved audience.
- **Verify:** `uv run pytest tests/test_web_routes.py -k 'kitchen or report' -x`; `uv run pytest tests/test_web_security.py -x`.
- **Required tests:** New access, empty/results, weather fallback, report and CSRF tests.

## Phase 10 — Jinja2 template architecture

### T027 Create base template and reusable accessible components

- [ ] Complete

- **Requirements:** FR-017, UI-001–UI-004; UX-AC-006–008; User.
- **Description:** Add `base.html` with semantic landmarks, English language, skip link, nav/footer and notices; includes for form errors, status, dish card and empty state. Keep Jinja autoescape and no raw user HTML.
- **Targets:** `templates/base.html`, `templates/includes/*.html`, `tests/test_web_templates.py` (new).
- **Dependencies:** T022, approved UI spec. **Parallel:** **[P]** with T028 asset preparation; separate files. Can precede T024 page integration.
- **Acceptance:** Each include renders with actual context; labeled controls and focus order possible without JS; no fake content.
- **Verify:** `uv run pytest tests/test_web_templates.py -k base -x`.
- **Required tests:** New template rendering/escaping checks.

### T028 Create page templates for approved flows

- [ ] Complete

- **Requirements:** FR-003–FR-007/010–FR-013/017, UI-001–UI-005; UX-AC-001–005; User.
- **Description:** Build Home/Menu/Register/Login/My orders and conditional Kitchen/Report templates from UI wireframes. No dashboard/services page, cart, fake metrics or dead controls.
- **Targets:** `templates/home.html`, `menu.html`, `register.html`, `login.html`, `orders.html`, conditional `kitchen.html`, `report.html`, `tests/test_web_templates.py`.
- **Dependencies:** T027 and relevant routes T024–T026 for integration; conditional templates wait C-101/C-103. **Parallel:** No with T027 template edits.
- **Acceptance:** Every visible action maps to a real route/domain result; empty/success/error states use real data and approved wording.
- **Verify:** `uv run pytest tests/test_web_templates.py -x`; `uv run pytest tests/test_web_routes.py -x`.
- **Required tests:** New rendered-state and escaping tests.

## Phase 11 — responsive frontend and local assets

### T029 Implement design tokens, responsive layout and progressive behavior

- [ ] Complete

- **Requirements:** NFR-008, UI-001–UI-004; UX-AC-006–008; User.
- **Description:** Add Modern Heritage Dhaba CSS tokens/layout at 320/768/1440 px; vanilla JS only for optional navigation/disclosure and pending-state enhancement; respect reduced motion. No React/Vue/other framework.
- **Targets:** `static/css/site.css`, `static/js/site.js`, `templates/base.html` (asset hookup).
- **Dependencies:** T027. **Parallel:** **[P]** with T030 asset work; avoid concurrent `base.html` edits with T027.
- **Acceptance:** No overflow/clipping; keyboard focus visible; controls remain functional without JS; approved colors/typography applied.
- **Verify:** `uv run pytest tests/test_web_templates.py -x`; browser checks at 320/768/1440, keyboard-only, JS disabled and reduced motion.
- **Required tests:** Template smoke checks plus manual/browser UI verification record.

### T030 Prepare licensed local food, font and icon assets

- [ ] Complete

- **Requirements:** UI-001/002/005; IMG-AC-001–004; User.
- **Description:** Source or generate only hero and four supported-dish images; verify rights, export responsive WebP, record provenance/alt text, add local Lucide icons and licensed fonts if used. Do not mislabel food or hotlink runtime assets.
- **Targets:** `static/images/*.webp`, `static/icons/*`, `static/fonts/*`, `specs/001-dhaba-express/image-assets.md` (source register).
- **Dependencies:** Approved UI/image spec; no domain dependency. **Parallel:** **[P]** with T022–T029 when separate files are owned.
- **Acceptance:** Local images render offline, correct dish mapping, documented rights, fallback if absent, readable crops.
- **Verify:** `uv run pytest tests/test_web_templates.py -k asset -x` if added; browser/offline image and crop review.
- **Required tests:** New asset-path smoke checks; manual license/provenance and responsive image review.

## Phase 12 — frontend/backend integration, security and accessibility

### T031 Integrate all approved pages with real domain results

- [ ] Complete

- **Requirements:** FR-017/018, NFR-008/009, UI-001–UI-005; AC-016, UX-AC-001–005; User.
- **Description:** Connect route context, forms, notices, template inheritance and images; test real account/menu/order/own-orders and approved operations flows. Remove any placeholder text/data and broken action.
- **Targets:** `dhaba/web.py`, `templates/*.html`, `static/js/site.js`, `tests/test_web_routes.py`, `tests/test_web_templates.py`.
- **Dependencies:** T025–T030 and C-101/C-102/C-103. **Parallel:** No; cross-layer integration.
- **Acceptance:** All displayed values come from persisted domain data; every control has a working outcome; CLI remains unchanged.
- **Verify:** `uv run pytest tests/test_web_routes.py tests/test_web_templates.py tests/test_web_security.py -x`; `uv run pytest`.
- **Required tests:** New end-to-end web integration tests; full instructor regression.

### T032 Audit security and WCAG 2.2 AA behavior

- [ ] Complete

- **Requirements:** FR-003/004/007/015/017, NFR-006/008, UI-002/003; AC-016/018, UX-AC-006–008; PDF pp. 31–33, 52–53, 58; User.
- **Description:** Verify CSRF, cookie flags/expiry, authz, SQL parameters, template escaping, no secret logs/tracked files, keyboard operation, labels, status announcements, contrast, target sizes and reduced motion. Fix concrete failures only.
- **Targets:** `dhaba/web.py`, `dhaba/web_auth.py`, `templates/*.html`, `static/css/site.css`, `tests/test_web_security.py`, `docs/verification.md`.
- **Dependencies:** T031. **Parallel:** No; final cross-cutting audit.
- **Acceptance:** Security tests pass; documented WCAG checks pass at required viewports; no global data leak or secret exposure.
- **Verify:** `uv run pytest tests/test_web_security.py -x`; `uv run pytest`; browser keyboard/contrast audit recorded in `docs/verification.md`.
- **Required tests:** New forged-CSRF, session isolation, authz, HTML escaping and log-secrecy tests plus manual accessibility checks.

## Phase 13 — final verification and documentation

### T033 Complete full regression, lint and run instructions

- [ ] Complete

- **Requirements:** All FR-001–FR-018, NFR-001–NFR-010, BR-001–BR-010, UI-001–UI-005; AC-001–AC-018; PDF pp. 57–58; User.
- **Description:** Run all instructor and added tests, Ruff, CLI/web smoke scenarios, browser UI checks; update README/architecture/traceability to delivered behavior, lockfile and image provenance; confirm ignored artifacts and record residual limitations. Prepare the instructor hand-in evidence (GitHub link and short full-order video or screenshots) when a repository/publishing destination is available.
- **Targets:** `README.md`, `docs/architecture.md`, `docs/verification.md`, `specs/001-dhaba-express/traceability-matrix.md`, `uv.lock`, `.gitignore` (if needed).
- **Dependencies:** T032. **Parallel:** No; final gate.
- **Acceptance:** All 35 untouched instructor cases plus approved new tests pass; Ruff passes; CLI and approved web flows work; docs reproduce setup; no secrets/generated files tracked; no unapproved feature is present.
- **Verify:** `uv sync`; `uv run pytest`; `uv run ruff check .`; `uv run python main.py`; `uv run uvicorn dhaba.web:app`; tracked-file review and 320/768/1440 browser audit.
- **Required tests:** Full instructor suite, all added domain/web tests, browser acceptance checks and manual CLI flow.

## Dependency checkpoints and coverage

The critical path is T001 → T002 → T004–T006 → T008–T009 → T010–T013 → T014–T015 → T016–T017 → T018–T021 → M7 → T022–T026 → T027–T032 → T033. T007 can run beside decorators; T018/T019 and T020 can be coordinated in separate files; T030 can run beside web work. Parallel markers never override file ownership or the approval gate. C-101/C-102 are now approved and implemented; `C-103` still blocks final T018/T026 ranking acceptance.

The seven instructor milestones map to T002–T021; every FR/BR has an implementation or preservation check, and every NFR/UI requirement has verification at T027–T033. No task covers the p. 59 bonus features, real payment, inventory, cart, rider tracking or unrelated restaurant pages.
