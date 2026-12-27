# Dhaba Express discovery

## Sources and classification

- **Confirmed instructor requirements:** `docs/instructor-requirements.pdf`, 60 pages, especially the project brief and milestones on pp. 46–58. It is the only instructor document present in `docs/`.
- **Existing test expectations:** `tests/conftest.py` and `tests/test_1_database.py` through `tests/test_7_app.py`. These define 35 collected cases from 30 test functions, including parametrized cases. See [test-analysis.md](test-analysis.md).
- **User-approved technical requirements:** Python, uv-managed `.venv`, `pyproject.toml`, `uv.lock`, FastAPI, Jinja2, HTML5/CSS3/vanilla JavaScript, responsive English UI, pytest, Ruff, SDD and TDD. These are project direction, not requirements asserted by the instructor PDF.
- **Unresolved questions:** see [assumptions.md](assumptions.md). None has been silently resolved.
- **Optional enhancements requiring approval:** instructor bonus ideas on p. 59 are outside the seven milestone baseline.

## Current assessment

The repository is a CLI starter, with a thin `main.py` runner and `dhaba.app` command dispatcher. Ready modules define settings, data shapes, errors, schema, seeded menu, logging and some integration scaffolding. Twenty-two functions still raise `NotImplementedError`; the app cannot complete its documented workflow. No application code, tests, configuration or dependencies were changed during discovery.

The PDF describes the finished CLI on pp. 46–58. It presents FastAPI conversion as a later direction on p. 59. A web interface can call the same domain functions after the CLI milestones work, but routes, sessions, form behavior, template design and web-specific security need an approved technical specification. Keep the CLI and instructor tests working.

## Requirement coverage

| Area | Instructor pages | Current state | Test coverage |
| --- | --- | --- | --- |
| uv setup and project configuration | 3–7, 50, 58 | `pyproject.toml`, `.env.example`, `.gitignore` exist; no `uv.lock` or `.venv` | None for setup |
| Database, menu seed, transactions | 48–50, 53 | Schema and seed defined; connection placeholder | Milestone 1 |
| Decorators | 49, 51 | Three placeholders | Milestone 2 |
| Accounts and security | 31–33, 47, 52, 58 | Errors and model ready; register/login placeholders | Milestone 3 |
| Menu and orders | 47–49, 53 | Models and signatures ready; order functions placeholders | Milestone 4 |
| Payment and weather | 44, 48, 54 | Simulated payment supplied; orchestration placeholders | Milestone 5 |
| Kitchen concurrency | 41–43, 48, 55 | Signatures ready; processing placeholders | Milestone 6 |
| Report and commands | 47, 49, 56 | Dispatcher and some commands ready; report/four commands placeholders | Milestone 7 |
| FastAPI web UI | 59 | Absent; user-approved extension | No instructor web tests |

## Blockers and recommended sequence

1. Review and approve the documented requirements and open decisions in [assumptions.md](assumptions.md).
2. Write and approve a technical plan that preserves the CLI and maps each documented capability to FastAPI/Jinja2 without adding business features.
3. Write and approve implementation tasks ordered by the seven milestones, with TDD evidence and a separate web integration phase.
4. Only after those approvals, implement milestone by milestone. Generate `uv.lock` and `.venv` with uv when dependency installation is authorized. Do not edit instructor tests.

The requested specification, technical plan and task approvals are a gate before application implementation. This discovery package is for review only.

