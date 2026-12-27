# Dhaba Express clarification record

**Status:** C-101 and C-102 approved by the user's latest full-stack instruction; C-103 remains open. The original clarification analysis below is retained for its rationale. Sources: instructor PDF page/slide numbers, starter modules, instructor tests, discovery documents, `spec.md`, and `traceability-matrix.md`.

## Approved implementation decisions

| ID | Decision | Approval source |
| --- | --- | --- |
| C-101 | Any authenticated browser user may use Kitchen and Report, matching the instructor's CLI login gate. These operations apply to all orders and global sales; no staff role is introduced. | User instruction: “Allow Kitchen and Report access to authenticated users according to the approved clarification.” |
| C-102 | Use signed HttpOnly SameSite cookies with finite expiration, server-side identity lookup, CSRF protection on state-changing forms, logout, and an environment-provided signing secret. | User instruction: “Implement the approved browser session model” followed by these controls. |
| C-103 | Ranking and tie semantics remain unapproved. The existing domain report uses delivered units and first-seen ties until clarified; do not claim the tie rule is settled. | No explicit selection yet. |

## Resolved by instructor and repository evidence

| ID | Finding | Evidence and decision | Affected requirements |
| --- | --- | --- | --- |
| C-001 | Does the project actually require registration? | **Yes.** PDF pp. 46–47 and 52 require customer registration and login; `accounts.py`, `app.py`, and T3 confirm. This is baseline, not an invented feature. | FR-003–FR-004, US-001 |
| C-002 | Is payment real? Is a rider service required? | **No.** README calls payment pretend; `services.call_payment_company` simulates delay/failure. PDF p. 48 describes a rider step, while `kitchen.py` specifies a 0.2-second wait. No card data, payment gateway or rider dispatch is specified. Preserve the simulated delay/status only. | FR-009, FR-011, BR-007 |
| C-003 | Is there an instructor-required staff/admin role? | **No.** PDF p. 56 gates cook/report on login; p. 59 lists staff-only access as a bonus. PDF p. 46's “owner” is narrative, not an authorization model. The CLI must use login only. Web access remains a user decision (C-101). | FR-014, BR-010, FR-017 |
| C-004 | What menu and order shape is required? | **One dish per order.** PDF p. 53 uses `dish_name` and quantity 1–20; `orders` table and `Order` dataclass have one dish field. Multi-dish orders are optional on p. 59. Four seed dishes and prices come from `database.py`, with chai/karahi prices illustrated on p. 47. | FR-001, FR-005–FR-006, BR-002–BR-003 |
| C-005 | Are statuses and weather fallback defined? | **Yes.** PDF pp. 48, 54–55 define the status path, failure isolation, precipitation threshold, 30-minute fallback and warning. T5–T6 confirm key cases. | FR-010–FR-012, BR-005, BR-008 |
| C-006 | Is `menu` login-protected? | **No in the starter.** `app.menu` does not call `Session.require_user`; PDF p. 56 specifically gates `order`, `my-orders`, `cook`, `report`. Preserve this CLI behavior. | FR-014, BR-010 |
| C-007 | Does p. 59 require replacing dataclasses/CLI with Pydantic/FastAPI? | **No.** The page describes a later direction, while pp. 49–58 and instructor tests require existing modules/signatures. The user's approved web layer must adapt shared domain logic and preserve the CLI. | FR-017–FR-018, NFR-009 |
| C-008 | Are there direct documentation/test contradictions? | **None found in the tested behavior.** T1–T7 refine examples and boundaries without demanding a contrary result. Gaps in test coverage do not cancel documented requirements. | All baseline requirements |

## Original product questions and trade-offs

| ID | Question and recommendation | Trade-offs | Blocked scope |
| --- | --- | --- | --- |
| C-101 | **Who may use web `cook` and `report`?** Recommend any authenticated user, matching CLI p. 56. | This preserves baseline behavior and avoids a new role; it also lets any customer trigger global cooking and see global sales. A staff-only choice is the p. 59 bonus and requires a new account/authorization feature and tests. Omitting these web controls would leave documented functions unexposed in the approved frontend. | FR-017, US-007, UI-005, AC-016; web authorization |
| C-102 | **How should web login persist?** Recommend a signed, HTTP-only, SameSite cookie with server-validated identity, an explicit logout action, and a finite lifetime specified in the UI/technical plan. | Simple browser use and no shared process session; requires CSRF/session-key management and explicit expiry behavior. Server-side session storage adds persistence/cleanup complexity. The PDF specifies only CLI process-local `Session`. | FR-017, AC-016; web session, CSRF, login/logout flow |
| C-103 | **What does `best_seller` mean when sales differ by quantity or tie?** Recommend most delivered units (`sum(quantity)`), then alphabetical dish name on ties. | Unit count reflects food sold; order count is simpler but treats quantity 20 as one sale. The PDF p. 47 example and T7 both select chai under either rule, so neither settles it. Tie behavior is absent. This decision affects the report value, not a new report feature. | FR-013, BR-009, AC-014 |

## Further specification gaps to resolve in the next approved artifacts

| ID | Category | Evidence, limit, and next treatment |
| --- | --- | --- |
| C-201 | Web contract | PDF p. 59 sketches `GET /menu` and `POST /orders` but no account, own-orders, cook/report, redirect, response or error routes. The UI/UX specification must define exact pages, paths and form states after C-101/C-102; do not infer an API product or extra features. |
| C-202 | Database constraints | `database.py` declares foreign-key references but does not enable `PRAGMA foreign_keys`; SQL has no quantity/status checks. PDF p. 53 requires application validation, not a schema migration. Preserve existing schema in baseline; the technical plan should assess connection-level FK enforcement for compatibility/security before proposing it. No new database constraint is approved here. |
| C-203 | Report edge cases | Starter `report.py` explicitly requires `best_seller = None` when nothing sold; PDF p. 47 gives only a nonempty example. Add acceptance coverage for zero sales and status counts. C-103 resolves ranking/ties. |
| C-204 | Ordering/CLI errors | PDF p. 56 shows numeric-text validation; T7 checks wrong inputs return strings but not exact wording. Keep documented `BadOrder`/friendly response and preserve `app.handle` behavior. Exact copy beyond shown examples is not a business rule. |
| C-205 | Weather edge cases | PDF p. 54 says “any problem” with weather falls back to 30; T5 checks HTTP 500 and missing field. The technical plan should test network/JSON errors and warning logging. No live-service reliability guarantee is implied. |
| C-206 | Payment determinism | Starter simulator uses randomness; T5–T6 monkeypatch payment. Keep the simulator as provided. New automated tests should control its output, and README/demo should disclose that a run may fail payment. A guaranteed-success demo mode would change behavior and needs separate approval. |
| C-207 | Concurrency/SQLite | `kitchen.process_all` is async while `orders.py` uses synchronous SQLite. PDF pp. 40, 55 and starter `app.py` show `to_thread` for blocking work. The technical plan must preserve stove timing and prevent web event-loop blocking without replacing module APIs. |
| C-208 | Scope/acceptance coverage | Instructor tests do not directly assert all CLI output, report ties/empty result, warning logs, `all_orders` laziness or all login gates; no web tests exist. Add focused tests after approval, never alter instructor tests. Map them to AC-006, AC-012–AC-016 and new UI criteria. |
| C-209 | Security/architecture | A single `app.Session` cannot represent multiple browser clients. The web plan must implement per-client identity and form protection, while leaving CLI `Session` intact. Session mechanism is pending C-102. |
| C-210 | Unsupported assumptions check | No source supports inventory, cart, real payment, reviews, delivery tracking, staff role, lockout, cancellation or crash recovery as baseline. PDF p. 59 explicitly labels several as bonus. Keep them out of approved scope. |

## Specification and matrix impact

The current `spec.md` and traceability matrix already identify C-101–C-103 as open or partly open. No source-supported change to their functional wording is needed now. Do not set their outcome in those files until the user approves a choice. The UI/UX specification and technical plan must turn C-101/C-102 into measurable web acceptance criteria, and the functional spec/matrix must be updated with the approved C-103 ranking/tie rule. This record is the review artifact for that decision.
