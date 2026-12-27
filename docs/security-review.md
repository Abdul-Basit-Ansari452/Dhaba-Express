# Dhaba Express security review

**Updated:** 2026-12-27. The instructor PDF pp. 31–33, 52–53, 58 and approved C-101/C-102 decisions define the relevant controls. Automated tests pass; browser penetration testing and production hosting review have not been performed.

| Control | Implementation and verification |
| --- | --- |
| Passwords | `accounts.register` stores Argon2 hashes; instructor tests verify no plaintext storage and generic wrong-credential errors. Web forms never echo passwords. |
| SQL and ownership | Untrusted values use SQLite `?` parameters. `orders_of(user)` scopes the My orders page; separate browser clients cannot see each other's orders. |
| Browser identity | `web_auth.py` signs cookie data with HMAC-SHA256 using `WEB_SESSION_SECRET` from `.env`/environment, sets HttpOnly and SameSite=Lax, enforces expiration, and loads the current user by ID from SQLite on each request. HTTPS or `WEB_SECURE_COOKIES=true` sets Secure. Tampered/expired cookies fail access tests. |
| CSRF | A signed anonymous form token protects registration/login; authenticated state-changing forms use a token bound to the signed session. Missing/wrong tokens return 403 in integration tests. |
| Protected operations | Order creation, own orders, Kitchen and Report require a valid browser user. Kitchen and Report are global operations available to any authenticated user under approved C-101. No staff role is implied. |
| Templates and errors | Jinja escaping protects stored dish text; unexpected HTML errors return a generic 500 page without exception details. Weather logging omits upstream error text that could contain secrets. |
| Configuration | `.env` is ignored; `.env.example` contains an empty secret placeholder. A local ignored `.env` was generated for live verification. No Git metadata is present, so tracked-secret checks cannot be completed here. |

**Remaining risks:** Set `WEB_SECURE_COOKIES=true` behind HTTPS and use a unique secret of at least 32 characters in each deployment. SQLite foreign-key declarations are not connection-enforced; C-202 remains a separate schema/connection decision. Verify secret handling, HTTPS termination, response headers, and browser behavior in the real deployment. C-103 report ranking/tie semantics remain open. The headless browser could not start in this sandbox, so this document does not claim a visual or interactive browser security audit.
