# Requirement coverage audit

**Updated:** 2026-12-27. **Authority:** [instructor PDF](instructor-requirements.pdf), [indexed requirements](instructor-requirements.md), and [approved specification](../specs/001-dhaba-express/spec.md). This audit records verified source and test status; it does not close open clarification C-103.

## Instructor requirements

| ID | PDF pages | Status | Evidence or remaining gap |
| --- | --- | --- | --- |
| R01 | 46–47, 49 | Implemented in source | Registration, ordering, kitchen, and report code exist; instructor suite passes. |
| R02 | 47, 56, 58 | Implemented in source | Seven CLI handlers exist; report builder now returns the required data. |
| R03 | 3–7, 50–58 | Partial | `uv.lock`, `.venv`, and full Pytest run exist; GitHub hand-in and full-order screenshots/video remain. No Git repository is present here. |
| R04 | 14, 27, 33, 58 | Implemented in source | Configuration, `.env` ignore rule, and secret-safe logging checks exist; tracked-file proof needs Git. |
| R05 | 48–50 | Implemented in source | Database milestone tests pass. |
| R06 | 21–22, 49, 51 | Implemented in source | Decorator milestone tests pass. |
| R07 | 31–33, 47, 52, 58 | Implemented in source | Account milestone tests pass. |
| R08 | 32, 52–53, 58 | Implemented in source | Parameterized SQL and instructor injection test pass. |
| R09 | 47, 53 | Implemented in source | Order validation and total tests pass. |
| R10 | 30, 48, 53, 55 | Implemented in source | Own-order and status persistence tests pass. |
| R11 | 48, 55 | Implemented in source | Kitchen milestone tests pass. |
| R12 | 48, 54 | Implemented in source | Payment retry and timeout tests pass. |
| R13 | 44, 47–48, 54 | Implemented in source | Weather estimate and fallback tests pass. |
| R14 | 41–43, 48, 55 | Implemented in source | Concurrent kitchen and stove-limit tests pass. |
| R15 | 47, 56 | Partial | Report order/status counts, delivered revenue, empty shape, and JSON round-trip pass. Best-seller ranking/ties await C-103 approval. |
| R16 | 26–27, 57–58 | Partial | All 35 instructor cases and project-wide Ruff checks pass; hand-in evidence remains open. |
| R17 | 58 | Unverified | Teacher-selected function explanation and hand-in walkthrough are not verified. |

**Count:** 17 total = **13 implemented in source + 3 partial + 1 unverified**. The complete Pytest run passed **63/63 cases**, including **35/35 untouched instructor cases**. This count records test execution, not completion of every acceptance criterion.

## Report acceptance and task status

| Requirement | Verification | Status |
| --- | --- | --- |
| FR-013 / BR-009 / AC-014 | `tests/test_7_app.py::test_report_counts_only_delivered_money` and `tests/test_domain_review.py::DomainReviewTests::test_report_counts_delivered_money_and_all_statuses` pass. Added checks verify every non-delivered status contributes no revenue and an empty dataset returns the required four-key shape. | Verified for these behaviors; best-seller ranking/tie semantics remain open under C-103. |
| T018 | The two named tests pass; the full suite passes. | Checkbox remains open because its approved ranking/tie acceptance condition is unresolved. |
| FR-017 / AC-016 | HTML account, order, own-order, kitchen and report routes delegate to existing domain functions. Per-client signed sessions, CSRF, validation, navigation and real output pass ten web workflow tests. | Implemented in source and integration-tested; browser visual/accessibility inspection remains. |
| T001–T017, T019–T025 | Locked uv sync, milestone tests, focused acceptance checks, deterministic CLI flow, session/CSRF and live uv-managed web startup pass. | 24 task checkboxes completed; 9 remain. |

The [traceability matrix](../specs/001-dhaba-express/traceability-matrix.md) remains a preimplementation snapshot. Its requirement-to-module/test mappings remain useful, but its status cells do not reflect this later fix. No approved business rule or specification was changed to close C-103.

## Remaining assignment gates

The protected web flows are implemented and integration-tested; C-101/C-102 were approved by the user. C-103 best-seller ranking/ties remains open, so T018 and T026 are not complete. Browser visual/accessibility inspection and local licensed font/Lucide assets remain incomplete. Project-wide `ruff check .` and `ruff format --check .` pass; an exemption for the untouched instructor test's nested context manager is scoped in `pyproject.toml`. Git hand-in and instructor p. 58 evidence remain unavailable. The [final test report](final-test-report.md) records the current test run and remaining gates.
