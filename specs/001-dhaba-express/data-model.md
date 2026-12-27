# Dhaba Express data model

**Status:** Draft description of the instructor starter; no schema change. Source: `dhaba/database.py`, `dhaba/models.py`, PDF pp. 48–50, 52–56. Requirement links: FR-001–FR-007, FR-011–FR-013, BR-001–BR-009.

```mermaid
erDiagram
    USERS ||--o{ ORDERS : places
    MENU ||--o{ ORDERS : identifies_dish
    USERS {
        INTEGER id PK
        TEXT username UK
        TEXT password_hash
    }
    MENU {
        TEXT name PK
        INTEGER price
        REAL cook_seconds
    }
    ORDERS {
        INTEGER id PK
        INTEGER user_id FK
        TEXT dish FK
        INTEGER quantity
        INTEGER total
        TEXT status
    }
```

| Table/field | Existing SQL constraint | Meaning and validation | Requirement |
| --- | --- | --- | --- |
| `users.id` | `INTEGER PRIMARY KEY` | Customer identifier; not exposed as secret | FR-003/004 |
| `users.username` | `TEXT UNIQUE NOT NULL` | Login name; duplicate raises `UsernameTaken` | BR-001 |
| `users.password_hash` | `TEXT NOT NULL` | Argon2 hash only; never plaintext or web output | FR-003, security |
| `menu.name` | `TEXT PRIMARY KEY` | Dish key; seed chai, naan, karahi, biryani | FR-001/005 |
| `menu.price` | `INTEGER NOT NULL` | Rupees; seed 80, 40, 1200, 350 respectively | BR-002/003 |
| `menu.cook_seconds` | `REAL NOT NULL` | Seed 0.5, 0.5, 2, 1.5 respectively | FR-011 |
| `orders.id` | `INTEGER PRIMARY KEY` | Returned order identifier | FR-006 |
| `orders.user_id` | `INTEGER NOT NULL REFERENCES users(id)` | Owning user; own-order queries filter this field | BR-004 |
| `orders.dish` | `TEXT NOT NULL REFERENCES menu(name)` | One dish per order; must exist in menu | BR-003 |
| `orders.quantity` | `INTEGER NOT NULL` | Application range 1–20 | BR-003 |
| `orders.total` | `INTEGER NOT NULL` | Stored price × quantity in rupees | BR-003 |
| `orders.status` | `TEXT NOT NULL DEFAULT 'placed'` | `placed`, `paid`, `cooked`, `delivered`, `failed` | BR-005 |

The SQL declares foreign keys but SQLite enforcement is not enabled by the starter. No `CHECK` constraint currently enforces quantity/status. Preserve this schema for the baseline; connection-level FK enforcement or schema additions need C-202 review. No address, payment card, rider, inventory, review or role table is authorized.

`User(id, username)`, `Dish(name, price, cook_seconds)` and `Order(id, user_id, dish, quantity, total, status='placed')` remain public dataclasses. HTTP form validation shapes, if added, are adapter-only and do not replace them. Use parameterized SQL and the `connect` context manager. `all_orders()` yields `Order` objects, allowing report input as an iterable (PDF pp. 30, 53; FR-007/013).

## Status and report data

```mermaid
stateDiagram-v2
    [*] --> placed
    placed --> paid: payment succeeds
    placed --> failed: payment fails after retries
    paid --> cooked: stove available and cooking completes
    cooked --> delivered: simulated rider wait completes
```

`build_report` returns `{orders: int, by_status: dict[str,int], revenue: int, best_seller: str | None}`. `orders` and `by_status` cover all rows; `revenue` and best seller use delivered orders only. Empty delivered sales imply `best_seller = None` per starter TODO. Ranking/ties await C-103. `save_report` writes JSON to `report.json` by default; generated file stays ignored (FR-013, BR-009).

## Transaction and concurrency boundaries

Open a connection per short read/write operation. `connect` commits a successful context, rolls back any exception and closes in `finally` (PDF p. 50). `set_status` changes both the in-memory object and persisted row. Kitchen tasks can update different orders concurrently; the technical implementation must preserve the instructor's timing tests and avoid sharing one SQLite connection across threads. No cross-process locking/queue behavior is promised by the assignment.
