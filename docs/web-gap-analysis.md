# Web integration gap analysis

**Updated:** 2026-12-27. The original `dhaba/web.py` registered only `GET /` and `GET /menu`. The missing paths were not hidden from OpenAPI; they had not been implemented or registered. The user has since approved authenticated Kitchen/Report access and signed browser sessions. The existing API contract requires server-rendered routes and does not approve a separate JSON business API.

| Instructor feature | Existing backend | Website page / action | OpenAPI path | Verification / remaining gap |
| --- | --- | --- | --- | --- |
| SQLite schema and menu seed | `database.create_tables` | Startup, then Menu | Internal lifespan | Database and live startup tests pass. |
| Registration and Argon2 hash | `accounts.register` | Register form | `GET/POST /register` | Form, CSRF, short password and duplicate tests pass. |
| Login and browser identity | `accounts.login`, `web_auth` | Login, logout | `GET/POST /login`, `POST /logout` | Separate clients, tamper, expiry and logout tests pass. |
| Persisted menu | `orders.get_menu` | Home/Menu cards | `GET /`, `GET /menu` | Stored data and local asset tests pass. |
| Single-dish order/validation | `orders.place_order` | Menu form, My orders result | `POST /orders` | Valid/invalid/CSRF/persistence tests pass. |
| Own-order listing/status | `orders.orders_of` | My orders table | `GET /orders` | Two-client ownership test passes. Manual status editing is not an instructor feature. |
| Simulated payment and retries | `services.take_payment` | Kitchen results | `POST /kitchen/process` | Domain and web workflow tests pass; no separate payment endpoint is approved. |
| Live weather estimate/fallback | `services.delivery_minutes` | Kitchen result | `POST /kitchen/process` | Instructor weather tests and deterministic web result pass; no standalone service page or endpoint is approved. |
| Concurrent kitchen processing | `kitchen.process_all` | Kitchen | `GET /kitchen`, `POST /kitchen/process` | Instructor concurrency tests and protected web result pass. |
| Delivered-sales report and JSON save | `report.build_report`, `save_report` | Sales report | `GET/POST /report` | Delivered revenue, status count, empty state and saved JSON tests pass. C-103 ranking/tie decision remains open. |
| CLI commands, decorators, errors, logging/config | `app`, `decorators`, `errors`, `logs`, `config` | CLI or internal support | No direct business endpoint | All 35 instructor cases and added domain checks pass; original CLI remains available. |

The root path renders the actual Home page. All listed HTML paths appear in OpenAPI; `/docs` is documentation, not the website. Browser rendering at the requested viewport widths could not be inspected because headless Chrome failed to launch in this restricted Windows environment. Inter and Playfair Display currently rely on CSS family names and system fallbacks; one local licensed Lucide menu icon is present, while the wider icon/font asset target remains incomplete.
