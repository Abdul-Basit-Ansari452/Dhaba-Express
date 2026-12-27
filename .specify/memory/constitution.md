# Dhaba Express Constitution

**Status:** Proposed for review  
**Scope:** All Dhaba Express specifications, implementation, tests, web UI, and documentation  
**Primary source:** `docs/instructor-requirements.pdf` (project brief and milestones, pp. 46–58)

This constitution governs how the instructor starter becomes a complete CLI project and a user-approved FastAPI/Jinja2 web application. It does not authorize implementation. The documented CLI behavior remains a required outcome; FastAPI is an added delivery layer, as suggested on instructor p. 59 and approved by the user.

## I. Documentation-first development

The instructor documentation is the primary source of truth for business functionality. Record a page or slide reference for every instructor requirement and link each feature to that requirement or to an explicitly approved enhancement. Use `docs/instructor-requirements.md` as the traceability index, checking the PDF when wording matters. Do not infer a business rule from UI convenience, framework conventions, or a bonus suggestion. Record gaps and conflicts in the specification and seek clarification before implementing the affected behavior.

## II. Spec-driven development and approval gates

Follow this sequence in order: **Discovery → Constitution → Specification → Clarification → UI/UX Specification → Technical Plan → Tasks → Analysis → Implementation → Verification**. Each artifact must state its scope, decisions, open questions, and acceptance criteria as applicable. Review and approval of the specifications, technical plan, and implementation tasks are required before application implementation begins. Analysis checks consistency and testability before implementation. If a later finding changes approved scope, update the affected artifacts and obtain approval for the change before building it. Do not implement unapproved features.

## III. Preserve the instructor architecture

Retain the starter modules, public classes and function signatures, `main.py` CLI entry point, required Python concepts, and instructor tests. Complete the intended placeholders within the existing architecture. Prefer additions that adapt existing domain functions over replacements. A breaking change requires a written reason, compatibility impact, test impact, and explicit approval. Preserve the seven milestone behaviors and the 35 instructor test cases (PDF pp. 49–58).

## IV. uv environment management

Use uv as the Python package manager and a project-local uv-managed `.venv`. Preserve the existing `pyproject.toml` and its instructor-defined `requires-python = ">=3.11"` constraint; make only approved, minimal dependency edits. Generate and commit `uv.lock` for reproducible resolution. Keep `.venv`, `.env`, caches and generated artifacts out of Git. Use `uv sync` for setup, `uv add` for production dependencies, `uv add --dev` for development dependencies, and `uv run` for scripts, tests, linting and app execution. Do not run `uv init` on this existing project. Do not add `requirements.txt` or use an alternative package manager unless explicitly required. Check that the tracked file set excludes secrets and generated files before delivery.

## V. Test-driven development

Keep all instructor tests intact. Never delete, weaken, skip, or rewrite a test merely to make it pass. For each implementation task, identify acceptance criteria, add focused unit or integration tests where instructor coverage is missing, see the relevant tests fail for the intended reason, implement, and rerun them. Run the corresponding milestone test module after each core task and the full suite before completion. Add web tests for routes, session boundaries, authorization, validation and rendered behavior once the web specification is approved. Report actual commands and results; never fabricate a pass.

## VI. Clean architecture

Apply KISS, DRY and separation of concerns. Use clear names, Python type hints and small functions with specific responsibilities. Keep ordering, payment, kitchen and reporting rules in the existing business modules; keep HTTP parsing, response mapping and templates in the delivery layer. Reuse `dhaba.database.connect` and existing services. Avoid an ORM, service framework, queue or other infrastructure without a demonstrated requirement and approval. Preserve the instructional use of context managers, generators, decorators, dataclasses, async tools, error handling, and parameterized SQL (PDF pp. 49–56).

## VII. FastAPI integration

FastAPI is a web delivery layer over the existing application, not a parallel business implementation. Route handlers call shared domain functions and map domain errors to appropriate web responses. Preserve the CLI entry point and instructor test behavior. Specify browser identity, authorization, forms, route contracts and sync/async boundaries before writing routes. The optional staff role on PDF p. 59 is not implied by the web layer.

## VIII. Professional frontend

Use FastAPI, Jinja2, HTML5, CSS3 and vanilla JavaScript. The English-language interface must be responsive, keyboard usable, accessible by semantic markup and readable contrast, and visually polished. It must expose real documented functionality: accounts, menu, orders, kitchen processing, weather-based estimate and report, as approved in the UI/UX specification. Do not present fake features, statistics, reviews, status, or controls. Every visible action must have a working outcome or be omitted.

## IX. Security

Validate untrusted input at delivery and domain boundaries; enforce the documented 1–20 order quantity and account rules. Store Argon2 password hashes, use SQL `?` parameters, protect `.env` and secrets, and never log passwords or tokens (PDF pp. 31–33, 52–53, 58). Scope customer order views to the authenticated user. The web specification must define session handling, authorization for protected actions, CSRF protection for state-changing forms, safe template escaping, and error handling. Avoid expanding permissions through a shared process-level session.

## X. Verification and documentation

A task is complete only when its acceptance criteria are demonstrated, relevant tests pass, lint/quality checks pass where configured, and run instructions and affected specifications are updated. Record limitations and unresolved decisions honestly. Keep evidence in test output or a concise verification record, including the command, result and environment. Never claim unrun checks passed.

## Requirement precedence and conflict handling

1. Instructor documentation and explicit assignment requirements.
2. Instructor test expectations.
3. Explicitly approved user technical and UI requirements.
4. Approved specifications.
5. Optional recommendations.

When two levels disagree, document the exact statements, source locations, affected behavior and possible resolutions. Clarify the conflict before changing the affected behavior. A test may refine an underspecified rule, but must not silently override a stated instructor requirement. Explicit user approval is needed for a deviation or optional enhancement.

## Definition of Done

Completion requires all of the following, with measurable evidence:

- **Functionality:** Every approved requirement has a traceability link and an acceptance check; the CLI completes registration → order → cook → report, persists the specified statuses and uses real menu, weather and report data. Approved web flows invoke the same domain behavior.
- **Tests:** All 35 instructor cases pass without alteration; task-specific tests and approved web unit/integration tests pass; the full pytest suite passes on the final code. Any excluded or blocked check is named and prevents an unqualified completion claim.
- **Code quality:** `uv run ruff check` passes once Ruff is configured; public signatures and required concepts remain intact; changes have readable types and focused responsibilities. No unrelated abstractions or dead controls remain.
- **Documentation and environment:** README gives reproducible uv setup, CLI/web run and test instructions; `uv.lock` is present and intended for Git; `.venv`, `.env`, caches and generated artifacts are excluded; requirement and architecture documents match the delivered behavior.
- **Security:** No secrets or plaintext passwords are tracked or logged; parameterized SQL and Argon2 remain in use; web input, sessions, protected actions and state-changing forms satisfy approved security criteria.
- **Frontend usability:** Approved pages render in English, work at mobile and desktop widths, support keyboard navigation and labeled controls, show useful errors, and contain no fabricated data or non-functional actions.

## Governance

Review this constitution before approving subsequent artifacts. Amendments must identify the changed principle, rationale, effect on approved specifications/tasks and approver. Preserve prior decisions in version history. Until approval, this document is a proposed standard, not permission to begin implementation.
