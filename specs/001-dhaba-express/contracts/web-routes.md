# Server-rendered web route contract

**Status:** Proposed for approval. Exact route names and post-success redirects may change during UI/technical review. Kitchen/report visibility is blocked by C-101; session creation/expiry/logout and CSRF mechanics are blocked by C-102; report ranking by C-103. All routes render Jinja2 HTML and call existing `dhaba` domain functions (FR-017, NFR-009). This file does not authorize implementation.

| Method/path proposal | Access | Request | Response/template | Requirement |
| --- | --- | --- | --- | --- |
| `GET /` | Public | None | `home.html`: brand and real menu preview | FR-005/017, UI-001/005 |
| `GET /menu` | Public | None | `menu.html`: stored dishes, prices, order forms or login guidance | FR-005/006, UI-005; PDF p. 59 |
| `GET /register` | Public | None | `register.html`: labeled form | FR-003, UI-002 |
| `POST /register` | Public + CSRF | Username/password form | Success confirmation/session per C-102; errors re-render labeled form | FR-003, AC-003/004 |
| `GET /login` | Public | None | `login.html` | FR-004 |
| `POST /login` | Public + CSRF | Username/password form | Session outcome per C-102; generic bad-credential error | FR-004, BR-001 |
| `GET /orders` | Authenticated | Session identity | `orders.html`: own orders only, empty state | FR-007, BR-004 |
| `POST /orders` | Authenticated + CSRF | Dish/quantity form | Saved order result/redirect; validation errors on menu form | FR-006, BR-003; PDF p. 59 |
| `GET /kitchen` | Pending C-101 | Session identity | `kitchen.html`: action and factual context | FR-011/017 |
| `POST /kitchen/process` | Pending C-101 + CSRF | No business fields | Results from `process_all`, estimate and empty state | FR-010–FR-012 |
| `GET /report` | Pending C-101 | Session identity | `report.html`: either current saved/generated summary per final workflow decision | FR-013 |
| `POST /report` | Pending C-101 + CSRF | No business fields | Generate/save report and render/redirect to actual summary | FR-013 |

No logout route is final until C-102 approves browser session semantics. If signed-cookie login is approved, propose `POST /logout` with CSRF to clear the cookie; this is session housekeeping, not an instructor business feature. No dashboard, services, checkout, rider or admin routes are planned.

## Template inheritance and context

`base.html`: document title, language `en`, viewport, skip link, header/nav, main landmark, footer, notice region, local CSS/JS/icon/font links. Pages extend the base and use small includes for dish card, field error, order row/status, empty state and report metric. Core forms work without JavaScript. Jinja autoescaping stays enabled. Every template receives only the data needed for that page, safe account display name/identity state, CSRF token for POST forms, and any flash/validation message. Do not pass `password_hash` or raw exceptions (UI-001–UI-005, security).

## HTTP result policy for review

- Success GET: 200 HTML. Valid POST: 303 redirect to a result/list page or 200 rendered result; select one consistent pattern during implementation task review.
- Invalid form/domain input: 400/422 HTML with preserved non-secret fields and linked error text. Duplicate username: safe 409 or form-level 400; choose consistently in final contract.
- Not signed in: redirect to login for browser navigation or return 401 for non-navigation requests; no order/report data. Forbidden under any stricter approved C-101 rule: 403.
- Unexpected error: 500 HTML without traceback or secrets, with server-side log. Weather failure alone is not a 500; use 30-minute fallback (FR-010/015).

Precise error status/redirect choices are HTTP presentation details, not new business rules. The technical plan must finalize and test them after C-101/C-102 and UI review.
