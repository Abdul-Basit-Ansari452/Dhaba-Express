# Dhaba Express traceability matrix

Companion to [spec.md](spec.md). **Source:** `PDF p.N` is `docs/instructor-requirements.pdf`; `User` is explicitly approved direction; `Starter` is repository code/config; `T1`–`T7` are instructor modules `tests/test_1_database.py` through `tests/test_7_app.py`. **Status in the tables below is the original discovery snapshot**, not the current implementation audit. See [current requirement coverage](../../docs/requirement-coverage.md) and [final test report](../../docs/final-test-report.md) for present code and verification status. `Ready` means existing scaffolding implements the stated part; `Partial` means some supporting code exists but requirement is unmet; `Missing` means no implementation; `Process` means a future verification/delivery obligation. `—` means no existing instructor test directly asserts the requirement, not that it is optional.

## Functional requirements

| ID | Class | Instructor reference / other authority | Existing module | Existing test | Acceptance | Status |
| --- | --- | --- | --- | --- | --- | --- |
| FR-001 | Mandatory assignment | PDF pp. 49–50; Starter schema | `dhaba/database.py` | T1 | AC-001 | Partial: schema/seed ready, connection blocks |
| FR-002 | Mandatory assignment | PDF p. 50 | `dhaba/database.py` | T1 | AC-002 | Missing |
| FR-003 | Mandatory assignment | PDF pp. 31, 47, 52 | `dhaba/accounts.py`, `errors.py`, `models.py` | T3 | AC-003, AC-004 | Partial: shapes/errors ready |
| FR-004 | Mandatory assignment | PDF p. 52 | `dhaba/accounts.py` | T3 | AC-005 | Missing |
| FR-005 | Mandatory assignment | PDF pp. 49, 53 | `dhaba/orders.py`, `database.py`, `models.py` | T1 indirect | AC-006 | Partial: seeded rows/model ready |
| FR-006 | Mandatory assignment | PDF pp. 47–48, 53 | `dhaba/orders.py` | T4, T7 | AC-007, AC-008 | Missing |
| FR-007 | Mandatory assignment | PDF pp. 48, 53, 55 | `dhaba/orders.py` | T4, T7 indirect | AC-009 | Missing |
| FR-008 | Mandatory assignment | PDF pp. 49, 51 | `dhaba/decorators.py` | T2 | AC-010 | Missing |
| FR-009 | Mandatory assignment | PDF pp. 48, 54 | `dhaba/services.py`, `config.py` | T5 | AC-011 | Partial: simulator/config ready |
| FR-010 | Mandatory assignment | PDF pp. 44, 47–48, 54 | `dhaba/services.py`, `config.py` | T5 | AC-012 | Partial: coordinates/config ready |
| FR-011 | Mandatory assignment | PDF pp. 48, 55 | `dhaba/kitchen.py`, `orders.py` | T6 | AC-013 | Missing |
| FR-012 | Mandatory assignment | PDF pp. 48, 55 | `dhaba/kitchen.py` | T6 | AC-013 | Missing |
| FR-013 | Mandatory assignment | PDF pp. 47, 56; Starter empty best seller | `dhaba/report.py` | T7 | AC-014 | Missing |
| FR-014 | Mandatory assignment | PDF pp. 47, 56; Starter command set | `dhaba/app.py`, `main.py` | T7 partial | AC-015 | Partial: CLI shell/three commands ready |
| FR-015 | Mandatory assignment | PDF pp. 47, 58 | `dhaba/app.py`, `errors.py`, `logs.py` | T7 | AC-008, AC-015 | Partial: handler ready; command functions missing |
| FR-016 | Mandatory assignment | PDF pp. 14, 26–27, 49, 58 | `dhaba/config.py`, `logs.py`, `.env.example` | — | AC-017 | Ready baseline; operational verification pending |
| FR-017 | User-approved web presentation | User; PDF p. 59 only as context | Future web adapter/templates; existing domain modules | — | AC-016, AC-018 | Missing; contract requires clarification |
| FR-018 | User-approved compatibility | User; PDF pp. 47, 56 | `main.py`, `dhaba/app.py` | T7 | AC-015, AC-017 | Partial: entry point exists; full flow missing |

## Non-functional requirements

| ID | Class | Instructor reference / other authority | Existing module/artifact | Existing test | Acceptance | Status |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-001 | User-approved technical / starter | User; Starter `pyproject.toml` | `pyproject.toml`, public `dhaba` API | T1–T7 compatibility | AC-017 | Ready constraint; verification pending |
| NFR-002 | Mandatory setup plus user direction | PDF pp. 3–7, 50, 58; User | `pyproject.toml`, `.gitignore`; future `uv.lock` | — | AC-017 | Partial: no lockfile or `.venv` |
| NFR-003 | Mandatory assignment / user TDD | PDF pp. 46, 57–58; User | `tests/` | T1–T7 (35 cases) | AC-017 | Process; suite not run |
| NFR-004 | User-approved technical | User | Future Ruff config/dependency | — | AC-017 | Missing |
| NFR-005 | Mandatory async / web constraint | PDF pp. 35–44, 54–55; User | `dhaba/services.py`, `kitchen.py`, `app.py` | T5–T6 | AC-011–AC-013 | Partial |
| NFR-006 | Mandatory assignment | PDF pp. 26–27, 47, 58 | `dhaba/logs.py`, `app.py` | T7 partial | AC-008, AC-012, AC-015 | Partial |
| NFR-007 | Mandatory assignment | PDF pp. 49, 58 | All `dhaba` modules | — | AC-017 | Process |
| NFR-008 | User-approved UI | User | Future templates/static assets | — | AC-018 | Missing |
| NFR-009 | User-approved architecture | User; constitution | Existing domain modules, future web layer | — | AC-016 | Process |
| NFR-010 | Mandatory hand-in / user reproducibility | PDF p. 58; User | `README.md`, `.gitignore`, future `uv.lock` | — | AC-017 | Partial: README/ignore ready; hand-in pending |

## Business rules

| ID | Class | Instructor reference / other authority | Existing module | Existing test | Acceptance | Status |
| --- | --- | --- | --- | --- | --- | --- |
| BR-001 | Mandatory assignment | PDF p. 52 | `dhaba/accounts.py`, `database.py` | T3 | AC-003–AC-005 | Partial |
| BR-002 | Mandatory assignment / starter values | PDF pp. 47, 53; Starter seed | `dhaba/database.py` | T1 | AC-001, AC-006 | Partial |
| BR-003 | Mandatory assignment | PDF p. 53 | `dhaba/orders.py` | T4, T7 | AC-007, AC-008 | Missing |
| BR-004 | Mandatory assignment | PDF p. 53 | `dhaba/orders.py` | T4 | AC-009 | Missing |
| BR-005 | Mandatory assignment | PDF pp. 48, 55 | `dhaba/kitchen.py`, `orders.py` | T4, T6 | AC-013 | Missing |
| BR-006 | Mandatory assignment | PDF pp. 43, 48, 55; Starter `.env.example` | `dhaba/config.py`, `kitchen.py` | T6 | AC-013 | Partial |
| BR-007 | Mandatory assignment / starter simulation | PDF pp. 48, 54; Starter README | `dhaba/services.py`, `config.py` | T5 | AC-011 | Partial |
| BR-008 | Mandatory assignment | PDF pp. 47–48, 54 | `dhaba/services.py` | T5 | AC-012 | Missing |
| BR-009 | Mandatory assignment | PDF pp. 47, 56 | `dhaba/report.py` | T7 | AC-014 | Missing |
| BR-010 | Mandatory assignment / starter public menu | PDF p. 56; Starter `app.py` | `dhaba/app.py` | T7 partial | AC-015 | Partial |

## User stories and web UI requirements

Stories are summaries of the linked requirements, not new business features. UI items are user-approved presentation requirements; the cited PDF pages support displayed business data only.

| ID | Class | Instructor reference / other authority | Existing module | Existing test | Acceptance | Status |
| --- | --- | --- | --- | --- | --- | --- |
| US-001 | Assignment story | PDF pp. 46–47, 52 | `accounts.py`, `app.py` | T3 | AC-003–AC-005 | Partial |
| US-002 | Assignment story + web presentation | PDF pp. 47, 53; User | `orders.py`, `app.py`; future web | T1 indirect | AC-006, AC-016 | Partial |
| US-003 | Assignment story + web presentation | PDF pp. 47, 53; User | `orders.py`, `app.py`; future web | T4, T7 | AC-007, AC-008, AC-016 | Missing |
| US-004 | Assignment story + web presentation | PDF pp. 48, 53; User | `orders.py`, `app.py`; future web | T4, T7 | AC-009, AC-016 | Missing |
| US-005 | Assignment story | PDF pp. 47–48, 54–56 | `services.py`, `kitchen.py`, `app.py` | T5–T6 | AC-011–AC-013, AC-015 | Missing |
| US-006 | Assignment story | PDF pp. 47, 56 | `report.py`, `app.py` | T7 | AC-014, AC-015 | Missing |
| US-007 | User-approved web presentation | User; PDF p. 59 context | Future web adapter/templates | — | AC-016, AC-018 | Missing |
| UI-001 | User-approved web presentation | User | Future templates | — | AC-016, AC-018 | Missing |
| UI-002 | User-approved web presentation | User | Future templates/forms | — | AC-018 | Missing |
| UI-003 | User-approved web presentation | User | Future CSS | — | AC-018 | Missing |
| UI-004 | User-approved web presentation | User | Future JS/forms | — | AC-016, AC-018 | Missing |
| UI-005 | User-approved web presentation | User; PDF pp. 47–48 for data | Future templates; domain modules | — | AC-016, AC-018 | Missing |

## Acceptance criterion evidence map

| AC | Source requirement(s) | Instructor reference / other authority | Module | Existing test | Status |
| --- | --- | --- | --- | --- | --- |
| AC-001 | FR-001, BR-002 | PDF pp. 49–50, 53; Starter seed | `database.py` | T1 | Pending |
| AC-002 | FR-002 | PDF p. 50 | `database.py` | T1 | Pending |
| AC-003 | FR-003, BR-001 | PDF pp. 31, 52 | `accounts.py` | T3 | Pending |
| AC-004 | FR-003 | PDF p. 52 | `accounts.py` | T3 | Pending |
| AC-005 | FR-004 | PDF pp. 32, 52 | `accounts.py` | T3 | Pending |
| AC-006 | FR-005 | PDF p. 53 | `orders.py` | — | Pending; add focused test |
| AC-007 | FR-006, BR-003 | PDF pp. 48, 53 | `orders.py` | T4 | Pending |
| AC-008 | FR-006, FR-015 | PDF pp. 47, 53, 56 | `orders.py`, `app.py` | T4, T7 | Pending |
| AC-009 | FR-007, BR-004 | PDF pp. 48, 53 | `orders.py` | T4 | Pending |
| AC-010 | FR-008 | PDF p. 51 | `decorators.py` | T2 | Pending |
| AC-011 | FR-009, BR-007 | PDF pp. 48, 54 | `services.py` | T5 | Pending |
| AC-012 | FR-010, BR-008 | PDF pp. 48, 54 | `services.py` | T5 | Pending; warning needs added test |
| AC-013 | FR-011, FR-012, BR-005, BR-006 | PDF pp. 48, 55 | `kitchen.py`, `orders.py` | T6 | Pending |
| AC-014 | FR-013, BR-009 | PDF pp. 47, 56 | `report.py` | T7 | Pending; status counts need added test |
| AC-015 | FR-014, FR-015, BR-010 | PDF pp. 47, 56, 58 | `app.py` | T7 | Pending; all login gates need added tests |
| AC-016 | FR-017, UI-001–UI-005 | User; PDF p. 59 context | Future web adapter/templates | — | Pending clarification and web tests |
| AC-017 | NFR-001–NFR-004, NFR-010 | PDF pp. 3–7, 57–58; User | Project configuration/README | T1–T7 | Pending execution |
| AC-018 | NFR-008, UI-001–UI-005 | User | Future templates/static assets | — | Pending UI specification and review |

## Open traceability decisions

- PDF p. 46 says the owner receives a report; p. 56 requires login for the report command; p. 59 makes staff roles optional. Web authorization must be clarified without adding a role by inference.
- PDF p. 59 names example FastAPI routes but no complete HTTP contract. The UI/UX specification and technical plan must define routes, browser identity and form security before implementation.
- The report tie-break and SQLite foreign-key enforcement are not specified. Clarify them rather than silently choosing business behavior.
- Existing tests cover 35 cases but do not directly test every acceptance criterion. Add focused tests after approval without editing instructor tests.
