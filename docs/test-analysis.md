# Instructor test analysis

The repository contains seven instructor test modules plus `tests/conftest.py`. The autouse fixture changes `config.DB_PATH` to a fresh temporary SQLite file and calls `create_tables()` for every case. There are 30 named test functions and 35 collected cases after parametrization. Tests were inspected, not run: the database fixture reaches the unimplemented `connect()`, and dependencies were not installed as requested.

| Test module | Cases | Expected behavior |
| --- | ---: | --- |
| `test_1_database.py` | 4 | Four menu rows ready; commit persists; exception rolls back; connection closes. |
| `test_2_decorators.py` | 5 | Command registry retains original function; async timer preserves name/result and logs; retry succeeds on later attempt, stops after three matching failures and does not retry another exception. |
| `test_3_accounts.py` | 6 | Register/login round trip; Argon2id hash without plaintext; indistinguishable bad credentials; duplicate name rejected; short password rejected; SQL injection input does not authenticate. |
| `test_4_orders.py` | 7 | Price × quantity and initial `placed`; unknown dish rejected; quantities 0, -1 and 21 rejected; orders scoped to user; updated status saved. |
| `test_5_services.py` | 6 | Three payment attempts after connection failure; timeout maps to failure; dry weather 30 minutes, rain 50, HTTP 500 or malformed payload 30. |
| `test_6_kitchen.py` | 3 | Three orders delivered and 30-minute estimate; four 0.5-second orders with two stoves complete in 1.1–1.9 s; one failed payment leaves another order deliverable. |
| `test_7_app.py` | 4 | Ordering requires login; CLI order total and own-orders line; malformed/unknown commands return strings; report counts only delivered revenue, identifies best seller and round-trips JSON. |

## Gaps and tensions

- The tests cover many core rules but do not assert CLI `cook` or `report` output formatting, `get_menu` shape directly, `orders_with_status` directly, `all_orders` laziness directly, logging detail, full status transition sequence, weather warning log, report `by_status`, empty best seller, or password/log secrecy beyond stored hash. These remain documented/starter requirements where stated.
- The PDF p. 56 says `order`, `my-orders`, `cook` and `report` check login. The existing `menu` command is public. Tests only check the `order` login gate. Keep the full documented gate in the specification.
- The PDF p. 46 describes an owner sales report, while p. 56 says only login is required for `report`; p. 59 presents staff-only controls as a bonus. Do not silently add an owner/staff role.
- The PDF p. 48 says payment within two seconds; `config.PAYMENT_TIMEOUT` defaults to 2 and tests override it to 0.05. Treat the setting as the operational limit.
- Kitchen test timing includes payment, cooking and rider delay; it is a coarse concurrency check and can be environment-sensitive. Do not optimize by removing documented steps.
- No instructor test covers FastAPI, Jinja2, browser sessions or web security. These require approved acceptance criteria and new project tests, without changing instructor tests.

The seven milestone commands are given on PDF pp. 50–57. TDD should run the matching module first, then the full suite after milestones. Current baseline failures are expected from placeholders; no baseline test run was attempted because dependency installation is deferred.
