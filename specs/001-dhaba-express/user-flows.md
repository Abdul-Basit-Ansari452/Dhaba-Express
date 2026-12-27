# Dhaba Express user flows

**Status:** Draft. Flow labels reference the master spec. Web access C-101 and browser session C-102 in `clarifications.md` are unresolved; conditional flows must not be implemented until decided. UI path names are proposals only.

## Flow 1 — discover menu and register

1. Public user opens Home and sees brand content plus a preview from the real menu (FR-005, FR-017, UI-001/005).
2. User chooses Menu and reads dish names/prices (FR-005; PDF p. 53).
3. User chooses Register; form gathers username and password with minimum-eight guidance (FR-003, BR-001; PDF p. 52).
4. On invalid password or duplicate username, show a specific, perceivable error; do not create an account (FR-003, AC-004, UI-002).
5. On success, show confirmation and establish browser identity only as C-102 permits; CLI registration already logs in via `app.Session` (FR-003, FR-017; Starter `app.py`).

## Flow 2 — log in and order one dish

1. User opens Log in; enters username/password (FR-004).
2. Unknown username and incorrect password show identical generic feedback (BR-001; PDF p. 52).
3. Authenticated user selects one known dish and a quantity 1–20 (FR-005/006, BR-003; PDF p. 53).
4. Invalid dish/quantity returns error with no saved order (AC-008). Valid submit creates one `placed` order, shows ID, dish, quantity and total Rs (AC-007; PDF pp. 47–48).
5. User opens My orders and sees only their persisted orders/statuses (FR-007, BR-004). No cart, card charge or live tracking step exists.

## Flow 3 — review own orders

1. Signed-out user requesting My orders receives login guidance, without exposing order data (FR-014, BR-004; C-102 controls redirect/session specifics).
2. Signed-in user sees a list of their own orders, including status (FR-007; PDF p. 53).
3. If none exist, show “No orders yet” and a View menu link. The action adds no business function (UI-005).

## Flow 4 — process kitchen orders (conditional C-101)

1. Authorized user reaches Kitchen. The page explains that processing applies to all `placed` orders and payment is simulated (FR-009/011; PDF pp. 48, 54–55).
2. User submits Process waiting orders with CSRF protection (FR-011; constitution security rule).
3. While pending, show a truthful busy state without fake progress. The backend handles payment, stove-limited cooking and weather concurrently (FR-009–FR-012).
4. On completion, show actual processed order IDs/dishes/statuses and 30/50-minute estimate (FR-010/011). Payment failure appears only on the affected order; other orders continue (FR-012).
5. If no waiting orders, show a factual empty state. Weather outage uses 30 minutes and logs a warning (FR-010; PDF p. 48).

## Flow 5 — generate report (conditional C-101/C-103)

1. Authorized user opens Report and triggers generation (FR-013/014; PDF p. 56).
2. Backend iterates all orders, computes counts by status, delivered-only revenue and best seller, then saves JSON (FR-013, BR-009).
3. Page displays the actual values. If nothing sold, show zero delivered revenue and no best seller. Ranking/tie copy awaits C-103 (FR-013; Starter `report.py`).

## Flow 6 — error and recovery

For account/order validation, preserve non-secret input and connect the message to the invalid field. For generic login failure, do not reveal which credential was wrong. For weather failure, show the normal estimate without claiming a weather observation. For unexpected failure, show a plain-English error without secrets and retain navigation to valid pages (FR-004/010/015, UI-002). All state-changing actions are server-validated; JavaScript may enhance feedback but cannot be required (UI-004).

## State and permission matrix

| Page/action | Public | Authenticated | Source |
| --- | --- | --- | --- |
| Home/Menu view | Yes | Yes | Starter `app.menu`; FR-005 |
| Register/Log in | Yes | Session behavior pending C-102 | FR-003/004 |
| Place order | Login guidance | Yes, own new order | PDF p. 56; FR-006/014 |
| My orders | Login guidance | Own records only | PDF pp. 53, 56; FR-007/014 |
| Kitchen | Denied | Pending C-101 | PDF p. 56; FR-011/014 |
| Report | Denied | Pending C-101 | PDF p. 56; FR-013/014 |

No standalone dashboard or services journey is specified. The proposed home, account, menu and own-orders flow can be finalized independently of the conditional operation pages, but the complete web contract waits for C-101/C-102.
