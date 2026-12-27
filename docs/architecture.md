# Dhaba Express architecture

**Status:** Proposed architecture, linked to `specs/001-dhaba-express/plan.md`. Business rules come from instructor PDF pp. 46–58; the approved FastAPI presentation follows p. 59's direction without replacing the CLI. No application changes have been made for this document.

## System context

```mermaid
flowchart TB
    Customer[Customer / authenticated CLI user] --> CLI[main.py + dhaba.app]
    Browser[Browser user] --> Web[FastAPI + Jinja2 web adapter]
    CLI --> Core[Existing dhaba domain modules]
    Web --> Core
    Core --> SQLite[(SQLite users, menu, orders)]
    Core --> Payment[Local simulated payment]
    Core --> Weather[Open-Meteo current precipitation]
    Core --> Log[Rotating file log]
```

The core module graph remains simple: `accounts` and `orders` use `database.connect`; `kitchen` uses `orders` and `services`; `report` consumes `orders.all_orders`; `app` dispatches CLI commands; the web adapter calls the same public domain functions. `models` and `errors` are shared types. `config` and `logs` provide cross-cutting settings and logging. There is one SQLite database and no queue, cache server, microservice or ORM (FR-001–FR-018, NFR-009).

## Data relationships

```mermaid
erDiagram
    users ||--o{ orders : places
    menu ||--o{ orders : contains_one_dish
    users {
        INTEGER id PK
        TEXT username UK
        TEXT password_hash
    }
    menu {
        TEXT name PK
        INTEGER price
        REAL cook_seconds
    }
    orders {
        INTEGER id PK
        INTEGER user_id FK
        TEXT dish FK
        INTEGER quantity
        INTEGER total
        TEXT status
    }
```

`orders` contains one menu dish and one owning user. Application logic validates quantity 1–20 and status progression; `connect` commits, rolls back and closes. See `specs/001-dhaba-express/data-model.md` for exact fields and unresolved SQLite foreign-key enforcement (C-202).

## Runtime flow

```mermaid
sequenceDiagram
    participant U as CLI or browser user
    participant A as CLI/web adapter
    participant O as orders
    participant K as kitchen
    participant S as services
    participant D as SQLite
    U->>A: select dish and quantity
    A->>O: place_order(user, dish, quantity)
    O->>D: insert placed order
    D-->>O: id
    O-->>A: Order
    U->>A: process waiting orders (authorized)
    A->>K: process_all()
    par each placed order
        K->>S: take_payment(order)
        S-->>K: success or PaymentFailed
        K->>D: save paid/cooked/delivered or failed
    and weather
        K->>S: delivery_minutes(client)
        S-->>K: 30 or 50 minutes
    end
    K-->>A: orders, estimate
    A-->>U: actual results
```

The web adapter isolates browser identities through `dhaba/web_auth.py`, verifies CSRF on POST forms, and enforces the approved authenticated Kitchen/Report access. Its templates read data but do not calculate totals or change status. Synchronous SQLite/Argon2 work runs in worker threads from async routes. The CLI `main.py` remains available and instructor tests remain untouched.

## Deployment boundary and decision gates

Local uv setup, web server command and verification are in `specs/001-dhaba-express/quickstart.md`. For external deployment, supply a unique session secret through the environment, use HTTPS and Secure cookies, ensure writable DB/log/report locations, back up SQLite and verify static asset rights. Hosting topology is not prescribed. C-101/C-102 are implemented; C-103 report ranking/ties remain open.
