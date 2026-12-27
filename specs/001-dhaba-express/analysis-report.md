# Dhaba Express consistency analysis

**Review type:** Independent, read-only review of the 60-page instructor PDF; `AGENTS.md`; constitution; discovery documents; `spec.md`; traceability matrix; clarifications; UI/UX, design-system and user-flow documents; technical plan, research, data model, API/web contracts, quickstart and architecture; `tasks.md`; current source and seven instructor test modules. **Status:** Analysis only. No application code, tests or existing specifications were changed. Tests were not run and dependencies were not installed.

## Implementation readiness verdict

**Not ready for implementation.** No critical documentation/test contradiction was found, but **high-severity approval and acceptance gaps** remain. C-101 (global web kitchen/report access), C-102 (browser identity/session), and C-103 (best-seller semantics) are unresolved; the task list explicitly blocks affected work. The constitution, functional spec, UI spec and plan still label themselves draft/proposed, and the required approval/analysis gate has not been completed. Correct the high findings below and obtain approval of the affected specifications/tasks before T001. This follows the user's stated stop condition and the constitution's sequence.

## Requirement coverage matrix

`R01`–`R17` are from `docs/instructor-requirements.md`, which cites the instructor PDF. “Covered” means specified and scheduled, not implemented or tested. “Gap” means explicit acceptance or verification evidence is incomplete. The current source still has 22 `NotImplementedError` functions.

| Instructor item | PDF pages | Specification | Acceptance | Task(s) | Review |
| --- | --- | --- | --- | --- | --- |
| R01 End-to-end restaurant flow | 46–47, 49 | FR-001–FR-015 | AC-001–AC-015 | T002–T021, T033 | Covered on paper; unimplemented |
| R02 CLI commands and friendly responses | 47, 56, 58 | FR-014/015, BR-010 | AC-008/015 | T020/021/033 | Covered; output checks partly added tests |
| R03 uv, tests, hand-in | 3–7, 50–58 | NFR-001–003/010 | AC-017 | T001/022/033 | Gap: no Git metadata/remote or concrete hand-in evidence path |
| R04 `.env`, no secrets in code/logs | 14, 27, 33, 58 | FR-016, NFR-006/010, security text | AC-003/017 indirect | T007/032/033 | **Gap:** no explicit secret-in-log/config acceptance criterion |
| R05 DB transaction and seed | 48–50 | FR-001/002, BR-002 | AC-001/002 | T002/003 | Covered |
| R06 command/timer/retry decorators | 21–22, 49, 51 | FR-008 | AC-010 partial | T004–T006 | **Gap:** AC-010 omits command registry, timer failure logging and retry warning/re-raise detail |
| R07 account rules | 31–33, 47, 52, 58 | FR-003/004, BR-001 | AC-003–005 | T008/009 | Covered |
| R08 parameterized SQL | 32, 52–53, 58 | Security, FR-003/004/006 | AC-005 indirect | T008/009/011/032 | **Gap:** direct acceptance for all untrusted SQL paths is absent |
| R09 menu/order validation and total | 47, 53 | FR-005/006, BR-003 | AC-006–008 | T010/011 | Covered |
| R10 own orders, generator, saved statuses | 30, 48, 53, 55 | FR-007, BR-004/005 | AC-009 partial | T012/013 | **Gap:** direct `all_orders` streaming and `orders_with_status` criteria are in tasks, not master AC |
| R11 status path and failure isolation | 48, 55 | FR-011/012, BR-005 | AC-013 partial | T016/017 | **Gap:** intermediate persisted `paid`/`cooked` not explicit in AC-013 |
| R12 timeout/retry | 48, 54 | FR-009, BR-007 | AC-011 | T014 | Covered |
| R13 weather and fallback warning | 44, 47–48, 54 | FR-010, BR-008 | AC-012 | T015 | Covered |
| R14 TaskGroup/two stoves | 41–43, 48, 55 | FR-011, BR-006 | AC-013 | T016/017 | Covered; timing test is environment-sensitive |
| R15 report/JSON and login gates | 47, 56 | FR-013/014, BR-009/010 | AC-014/015 partial | T018–T021 | **Gap:** empty report/best-seller ranking and all four login gates need explicit master AC; C-103 blocks ranking |
| R16 logs/security/35 tests | 26–27, 57–58 | NFR-003/006, security text | AC-017 partial | T007/032/033 | **Gap:** useful log and no-secret checks not measurable in master AC |
| R17 explain selected function | 58 | NFR-007 | AC-017 indirect | T033 broadly | **Gap:** no task/check records an explanation or walkthrough |

All 17 instructor-index entries are represented in the spec or plan. The table identifies incomplete verification definitions; it does not assert that the program meets them.

## Severity-ranked findings

| ID | Severity | Finding and evidence | Recommended correction |
| --- | --- | --- | --- |
| A-01 | **High** | **Product decisions block implementation.** `clarifications.md` C-101/C-102/C-103 remain pending. C-101 changes who can trigger global processing/read global sales; C-102 determines web identity/CSRF; C-103 determines report results. `tasks.md` blocks T018, T023 and T026; `plan.md`/contracts are provisional. | Obtain explicit choices, record them in clarifications, update `spec.md`, matrix, UI/route contracts, plan and affected task ACs. Do not infer a staff role or a session scheme. |
| A-02 | **High** | **Master acceptance criteria do not fully prove several mandatory instructor requirements.** `spec.md` AC-010 omits command registration and failure-path logging; AC-009 omits direct status filtering/generator; AC-013 omits persisted intermediate statuses; AC-014 omits empty report; AC-017 is an environment/suite check rather than log secrecy or function explainability. Tasks propose some tests but the master spec/matrix do not trace them. PDF pp. 27, 30, 48–51, 53, 55, 58 require these behaviors. | Add explicit Given/When/Then criteria for each gap, map to new focused tests and task IDs; keep instructor tests unchanged. Include a measurable explanation/walkthrough check for p. 58. |
| A-03 | **Medium** | **Requirement-to-task traceability is incomplete.** The matrix maps requirement → module/test/AC/status but has no task column. A literal ID scan of 43 FR/NFR/BR/UI IDs found `NFR-004`, `NFR-005`, `NFR-009`, `UI-003` absent as explicit task IDs; related work exists by prose or blanket T033 ranges. `US` and UI acceptance IDs are also not systematically task-mapped. | Add task references and verification method to the matrix, including explicit IDs in the relevant task bullets; avoid treating T033's “all” range as the sole coverage. |
| A-04 | **Medium** | **Web HTTP contract is not executable as written.** `contracts/web-routes.md` leaves POST redirect vs render, duplicate-name 400 vs 409, signed-out redirect vs 401, report GET behavior and logout route unresolved. Some depend on C-101/C-102; others are presentation choices. | After C-101/C-102, select one status/redirect/result policy per route, document request/response states and test them before web implementation. This adds no business feature. |
| A-05 | **Medium** | **Git hand-in and lockfile verification lack a repository boundary.** This workspace has no `.git` directory (`git status` previously reported not a repository). The constitution requires committing `uv.lock`; PDF p. 58 requires a GitHub link and screenshots/video. T001/T033 say to check tracked files only “where Git metadata exists” or “when destination available.” | Record a separate hand-in dependency: establish/identify the intended Git repository and remote before claiming a committed lockfile or completed submission. Do not initialize/publish without authorization. |
| A-06 | **Medium** | **Security design is directionally sound but underspecified.** `plan.md` recommends signed cookies and CSRF, while C-102 is open. No final key rotation, expiry, CSRF token lifecycle, login/register CSRF bootstrap or cookie invalidation contract exists. | Resolve C-102, then specify one complete per-client session/CSRF flow and tests. Keep CLI `Session` separate; no new business feature is needed. |
| A-07 | **Low** | **Database enforcement remains open but is not a current conflict.** Starter schema declares foreign keys; `connect()` does not enable SQLite FK enforcement. `data-model.md` and C-202 correctly preserve schema and flag review. | Decide explicitly during technical review whether connection-level enforcement is compatible; document the decision and test it if changed. Do not silently add schema constraints. |
| A-08 | **Low** | **Asset and accessibility proof is future work.** UI spec defines WCAG 2.2 AA targets, responsive widths and image rights, but there are no assets or browser tests yet, as expected before implementation. | Keep T029–T032 acceptance evidence, verify contrast/keyboard/motion and complete asset license register before release. |

## Specification consistency and scope assessment

- **No direct instructor/test contradiction found:** Seven instructor modules contain 30 test functions, producing 35 cases with parametrization. Their expected behavior aligns with PDF milestones. The 22 application placeholders explain why the suite is not currently green. Without Git history, this audit can confirm the files are present and that this review did not edit them, but cannot independently prove byte-for-byte identity with the instructor originals.
- **No unsupported baseline business feature found:** The UI home page is brand/navigation over real menu data; there is no cart, inventory, real payment, delivery tracking, reviews or fabricated sales. Staff access is labeled optional and blocked by C-101. Logout is proposed only as browser session housekeeping under C-102, not silently implemented.
- **Architecture is preserved on paper:** `main.py` and public `dhaba` module signatures remain; FastAPI/Jinja2 is specified as an adapter over the same domain functions, SQLite remains the only DB, and no ORM/queue/microservice is proposed. Actual compliance must be checked during implementation.
- **uv is consistent on paper:** Python `>=3.11`, existing `pyproject.toml` entries, uv-managed `.venv`, generated/committed `uv.lock`, `uv sync`, `uv add`, `uv add --dev`, `uv run`, and ignore rules appear across constitution, plan, quickstart and tasks. No dependency was installed for this audit.
- **Frontend scope matches the user direction:** Home, Menu, Account, My orders and conditional Kitchen/Report map to FR-003–FR-017 and UI-001–005. No standalone dashboard/services page is required. C-101/C-102 must settle protected navigation and forms before final approval.

## Recommended correction order

1. Resolve C-101/C-102/C-103 with the user and update the approved artifacts consistently. Keep the CLI rule from PDF p. 56 intact.
2. Expand master ACs for R04/R06/R08/R10/R11/R15/R16/R17; add corresponding matrix rows and task/test mappings.
3. Finalize web route outcomes and security mechanics. Record the C-202 database decision without changing the instructor schema unless justified.
4. Add explicit task coverage in the traceability matrix, then re-run this consistency analysis. Obtain approval of constitution/specifications/UI/plan/tasks before T001.
5. At implementation time, record a true baseline test run and preserve the instructor tests; later prove the full 35-case suite plus new tests and UI checks.

**Approval request required:** Because A-01 and A-02 are high severity, this review stops here. Correcting the specifications would change review artifacts beyond this read-only analysis and needs the user's approval, as requested in the review instructions. No implementation should begin until the corrected specifications and tasks are approved.
