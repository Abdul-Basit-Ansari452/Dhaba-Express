# HTTP/API contract boundary

**Status:** Proposed contract, pending C-101/C-102 and technical-plan approval. No standalone JSON REST API is required by `spec.md`. The approved user request is a server-rendered web interface; PDF p. 59 gives `GET /menu` and `POST /orders` as illustrative FastAPI route shapes. Do not add `/api/v1`, generic CRUD, payment or weather endpoints merely to appear RESTful.

## Contract principles

- GET is read-only; POST performs account creation/login, order placement, kitchen processing or report generation. Use no GET for state changes (FR-003–FR-017).
- HTML form requests use `application/x-www-form-urlencoded`; successful POSTs use a redirect or render the result as specified in `web-routes.md`. Exact redirect target is provisional (UI-004, C-201).
- Every state-changing POST requires CSRF verification and applicable browser identity. Passwords are never echoed, serialized in logs or returned to templates (security, C-102).
- Use domain functions as the source of truth. HTTP schemas parse strings/integers but do not implement price/status business logic (NFR-009).
- Map known validation/authentication failures to safe 4xx responses with accessible HTML feedback; log unexpected failures and return safe 500 content (FR-015).
- No browser-side call to the weather API or simulated payment; these remain server-side services (FR-009/010).

## Proposed request and response shapes

| Operation | Input shape | Success shape | Known failure shape | Source |
| --- | --- | --- | --- | --- |
| Register | `username: str`, `password: str`, CSRF token | User identity/session outcome per C-102; HTML confirmation | Short password or duplicate username, form feedback | FR-003, AC-003/004 |
| Log in | `username: str`, `password: str`, CSRF token | Per-client session outcome per C-102 | Same generic message for unknown/wrong credentials | FR-004, AC-005 |
| Menu read | No body | HTML dish list from `dict[str,Dish]` | Safe server error | FR-005, AC-006 |
| Place order | `dish: str`, `quantity: int` parsed from form, CSRF token | HTML result with `id`, `dish`, `quantity`, `total`, `status` from saved `Order` | `BadOrder`, invalid integer, unauthenticated | FR-006, AC-007/008 |
| Own orders | No body; authenticated user ID | HTML list of that user's `Order` objects | Unauthenticated response | FR-007, AC-009 |
| Process kitchen | CSRF token; authorized identity under C-101 | HTML list of processed `Order` results plus `minutes: int` | Unauthenticated/unauthorized, safe server error | FR-010–FR-012, AC-013 |
| Build report | CSRF token if generation/save is explicit; authorized identity under C-101 | HTML summary `orders`, `by_status`, `revenue`, `best_seller` | Unauthenticated/unauthorized, safe server error | FR-013, AC-014 |

The report route must not disclose global data to a user class excluded by C-101. `password_hash`, internal exceptions, log paths and raw upstream responses are never public response fields. `minutes` is an estimate for the processing run, not tracking data. Values shown in templates are escaped.

## REST/JSON decision

No JSON endpoints are part of this plan. If later explicitly approved, define separate versioned paths, authentication, JSON schemas, error format, status codes and tests in a new contract amendment before implementation. The existing dataclasses remain domain models; Pydantic may be used at an HTTP boundary but must not replace instructor public signatures (FR-018).
