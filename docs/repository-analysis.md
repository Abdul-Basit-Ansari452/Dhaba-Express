# Repository analysis

## Inventory and architecture

`README.md` describes the CLI, `uv sync`, `.env` copy, `uv run main.py` and pytest. `pyproject.toml` sets Python `>=3.11`, dependencies `argon2-cffi`, `httpx2`, `python-dotenv`, and dev dependency `pytest`; it has no FastAPI, Jinja2 or Ruff entries. `.env.example` supplies DB path, log path, Open-Meteo URL, two stoves and a two-second payment timeout. `.gitignore` excludes `.venv`, `.env`, database, logs and `report.json`. uv is available on PATH, but `uv.lock` and `.venv` are absent. No dependencies were installed for this review.

`main.py` calls `asyncio.run(dhaba.app.run())`. `dhaba/__init__.py` is empty. `dhaba/app.py` owns the CLI session, command handlers, error-to-message boundary and input loop. Domain modules communicate through dataclass models and SQLite; `kitchen.py` orchestrates payment, weather and order status. `config.py`, `errors.py`, `models.py` and `logs.py` are substantially ready.

| Module | Responsibility and public signatures | State |
| --- | --- | --- |
| `database.py` | `connect() -> Iterator[sqlite3.Connection]`; `create_tables() -> None`; users/menu/orders schema, four seeded dishes | Schema/seed ready; `connect` missing |
| `decorators.py` | `command(name)`, `async_timer(func)`, `retry(times, on)`; global `COMMANDS` | All three missing |
| `accounts.py` | `register(username, password) -> User`; `login(username, password) -> User` | Both missing; Argon2 hasher ready |
| `orders.py` | `get_menu() -> dict[str,Dish]`, `place_order(user,dish_name,quantity=1) -> Order`, `orders_of(user) -> list[Order]`, `orders_with_status(status) -> list[Order]`, `set_status(order,status) -> None`, `all_orders() -> Iterator[Order]` | All six missing |
| `services.py` | `call_payment_company(order)`, `take_payment(order)`, `delivery_minutes(client) -> int` | Simulated payment ready; other two missing |
| `kitchen.py` | `process_order(order,dish,stoves) -> None`, `process_all() -> tuple[list[Order],int]` | Both missing |
| `report.py` | `build_report(orders) -> dict`, `save_report(report,path='report.json') -> None` | Both missing |
| `app.py` | `Session.require_user`, async `register`, `login`, `menu`, `order`, `my_orders`, `cook`, `report`, `handle`, `run` | Session, first three commands, dispatcher and loop ready; four commands missing |
| `config.py`, `models.py`, `errors.py`, `logs.py` | Environment values; `User`, `Dish`, `Order`; domain exceptions; rotating file logging | Implemented baseline |

Every missing function above has a TODO and `raise NotImplementedError`: 22 functions total (1 database, 3 decorators, 2 accounts, 6 orders, 2 services, 2 kitchen, 2 report, 4 app). No other application `pass` placeholder was found. The `pass` in `tests/test_1_database.py` is a deliberate empty context body.

## Database and business constraints

SQLite tables: `users(id, username UNIQUE NOT NULL, password_hash NOT NULL)`, `menu(name PRIMARY KEY, price INTEGER NOT NULL, cook_seconds REAL NOT NULL)`, and `orders(id, user_id, dish, quantity, total, status DEFAULT 'placed')`. Menu seed is chai Rs 80/0.5 s, naan Rs 40/0.5 s, karahi Rs 1200/2 s, biryani Rs 350/1.5 s. The schema declares foreign-key references, but the current code does not enable SQLite foreign-key enforcement; this needs an explicit plan decision if required. The schema also does not enforce positive prices, quantity range or enumerated status in SQL; those are application rules.

The current CLI stores one `User | None` in `Session`. `handle()` tokenizes a line, dispatches through `COMMANDS`, converts `DhabaError` into a friendly message, and logs unexpected errors. `run()` initializes logging/tables and loops until `quit`. Account hashing and SQLite work are synchronous; the existing `register`/`login` CLI handlers use `asyncio.to_thread` for them. `services.call_payment_company` is a simulated external payment with random delay/failure. Weather uses Karachi coordinates via Open-Meteo and must degrade to 30 minutes if unavailable.

## FastAPI/Jinja2 integration assessment

The safest extension point is a separate web adapter that invokes the same account, order, kitchen and report functions while retaining `main.py` and CLI dispatch. HTML templates should display the documented menu, account forms, own orders, cooking results and report without inventing new business workflows. FastAPI route signatures can use typed inputs and `DhabaError` mapping. Synchronous SQLite and Argon2 work need appropriate thread handling at the web boundary. A shared `Session` object is unsuitable for independent web clients; the approved plan must specify per-client authentication/session storage, CSRF handling for forms, and whether `cook`/`report` remain available to any logged-in user as the CLI currently specifies. The p. 59 staff-account idea is optional and cannot be assumed. No web code or dependency change was made.
