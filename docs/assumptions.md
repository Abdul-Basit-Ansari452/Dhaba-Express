# Assumptions and open decisions

## Confirmed boundaries

- The instructor PDF is the primary source for business rules (pp. 46–58); starter signatures and instructor tests clarify expected behavior without replacing it.
- FastAPI, Jinja2, responsive English UI, Ruff and uv-managed reproducibility are user-approved technical requirements. They are not evidence of additional restaurant features.
- No application implementation, test edit, config overwrite or dependency installation is authorized until the specifications, technical plan and tasks have been reviewed and approved.

## Unresolved questions for the specification review

1. **Web authentication:** How should browser identity persist between requests (signed cookie or another approved mechanism), and what session lifetime/logout behavior is desired? The PDF has only a process-local CLI `Session` (p. 56).
2. **Web access to `cook` and `report`:** The milestone says login is required (p. 56); p. 46 calls the report an owner report; p. 59 makes staff roles optional. Should web access mirror the CLI login gate until a separate role feature is approved?
3. **Web route contract:** Page 59 sketches `GET /menu` and `POST /orders`, but does not define account, kitchen, report or HTML routes, response formats, redirects or error presentation. These need explicit acceptance criteria.
4. **Database enforcement:** The SQL declares foreign keys but does not enable SQLite foreign-key enforcement. Should the plan activate it as a correctness/security measure, and should constraints such as quantity/status also be enforced in SQL? Avoid changes that alter instructor tests without review.
5. **Report tie-break:** The PDF does not define how to choose `best_seller` on tied delivered dish counts. The plan should state a deterministic rule.
6. **Payment simulation:** The fake company uses randomness (starter `services.py`). Decide how web demos and tests control this without inventing real payment integration.
7. **User-facing delivery time:** The PDF examples show a weather-based estimate after `cook` (pp. 47–48); no separate tracking workflow is specified. Confirm the UI shows an estimate only, not live tracking.

## Optional enhancements requiring separate approval

The p. 59 bonus list: unpaid-order cancellation, staff roles, temporary account lockout, multiple dishes per order and recovery of interrupted orders. None belongs in the baseline implementation plan without explicit approval.

## Proposed review gate

Approve or correct this discovery package first. Next prepare a formal functional/web specification, architecture plan and ordered TDD tasks for separate review. Application code begins only after those artifacts are approved, as requested.
