# Instructor requirements traceability

Source: `docs/instructor-requirements.pdf` (PDF page numbers match printed slide numbers). Pages 1–45 teach general concepts; pp. 46–58 specify Dhaba Express. Page 59 offers optional bonus ideas and a later FastAPI direction. The list below records the project requirements and applicable non-functional constraints; teaching exercises on pp. 15, 23, 34 and 45 are not Dhaba Express features.

| ID | Classification | Requirement | Source page(s) |
| --- | --- | --- | --- |
| R01 | Confirmed instructor requirement | Build a small-restaurant order system in seven milestones; customer registration, food ordering, payment, concurrent kitchen processing and owner sales report form the end-to-end flow. | 46–47, 49 |
| R02 | Confirmed instructor requirement | Provide CLI commands `register`, `login`, `menu`, `order`, `my-orders`, `cook`, `report`; give readable replies and handle bad input without crashing. The demonstrated flow includes registration, ordering, cooking and report. | 47, 56, 58; command list in starter |
| R03 | Confirmed instructor requirement | Use uv for setup/run, Python project metadata, isolated environment and lockfile; run milestone tests with pytest. Submit a GitHub link, run instructions in README and a short video or screenshots of a full order. | 3–7, 50–58 |
| R04 | Confirmed instructor requirement | Keep settings in `.env`/one config module and exclude `.env` from the repository; do not put secrets or passwords in code or logs. | 14, 27, 33, 58 |
| R05 | Confirmed instructor requirement | Database connection yields rows by name, commits success, rolls back errors and always closes. Create tables and seed the menu. | 48–50 |
| R06 | Confirmed instructor requirement | Implement `@command`, async timer and retry decorators; retry only the specified error, log failures and re-raise after final attempt. | 21–22, 49, 51 |
| R07 | Confirmed instructor requirement | Registration rejects passwords shorter than eight characters, stores Argon2 hash, and rejects reused username with `UsernameTaken`; login gives the same failure message for unknown name and wrong password. | 31–33, 47, 52, 58 |
| R08 | Confirmed instructor requirement | Use parameter placeholders (`?`) for untrusted SQL values. | 32, 52–53, 58 |
| R09 | Confirmed instructor requirement | Return menu dishes by name; reject unknown dish and quantity outside 1–20 with `BadOrder`; calculate total as price × quantity and persist order. | 47, 53 |
| R10 | Confirmed instructor requirement | Show only a user's own orders; yield all orders incrementally; persist each order status transition. | 30, 48, 53, 55 |
| R11 | Confirmed instructor requirement | Status path is `placed → paid → cooked → delivered`; after exhausted payment attempts use `failed`. Failed payment for one order must not prevent others. | 48, 55 |
| R12 | Confirmed instructor requirement | Simulated payment has a timeout (default two seconds), maps slow/broken calls to `PaymentFailed`, and retries up to three total attempts. | 48, 54 |
| R13 | Confirmed instructor requirement | Read live weather through an async HTTP client; precipitation above zero yields 50 minutes, otherwise 30. Weather errors log a warning and default to 30 minutes. | 44, 47–48, 54 |
| R14 | Confirmed instructor requirement | Process placed orders concurrently with one TaskGroup and a shared stove semaphore (default two stoves); save status after each step. | 41–43, 48, 55 |
| R15 | Confirmed instructor requirement | Report includes total order count, counts by status, delivered-only revenue and best-selling dish; save JSON. The CLI `order`, `my-orders`, `cook`, `report` commands require login. | 47, 56 |
| R16 | Confirmed instructor requirement | Provide useful file logging, sensible exception handling, hashed passwords, safe SQL, and an end-to-end program that passes all 35 tests. The rubric allocates 35/20/15/15/15 marks for working behavior/async/errors and logs/security/explanation. | 26–27, 57–58 |
| R17 | Confirmed instructor requirement | Be able to explain any function selected by the teacher. | 58 |

## Mandatory Python concepts demonstrated

The project mapping on p. 49 and milestone slides require: type hints and typed data shapes (pp. 8–10, 18); modules and settings (pp. 13–14); classes/dataclasses and exception inheritance (pp. 16–18, 25); decorators and forwarding arguments (pp. 11–12, 19–22, 51); error handling and logging (pp. 24–27); context managers, `with` and `yield` generators (pp. 28–30, 50, 53); hashing and parameterized SQL (pp. 31–33, 52–53); `async`/`await`, `to_thread`, TaskGroup, timeout and semaphore (pp. 35–43, 54–56); async HTTP and JSON (pp. 44, 54, 56).

## Scope boundary

Page 59 lists **optional enhancements requiring approval**: cancel unpaid orders, staff-only controls, account lockout, multi-dish orders and resumption after shutdown. It also sketches eventual FastAPI routes, Pydantic models, yield dependencies and exception handlers. Those sketches are direction, not an API contract. The user's approved FastAPI/Jinja2 direction requires its own specification before implementation.
