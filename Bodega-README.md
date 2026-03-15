# Bodega

Welcome to the Bodega project! This is the backend for our store.
The cashiers use the frontend to call this API.

## How to run
To start the server, just run (automatically creates and uses a venv):
`make dev`

## Tests
Run `make e2e` to run functional tests. (Uses in memory SQLite db)

## Database
We use SQLite because it's easy. When you run the app via `make run`,
alembic will create a file called `bodega.db`.
**IMPORTANT:** If the database gets corrupted or you want to start over,
just delete `bodega.db` and rerun `make dev`. It will create a fresh one!

## Endpoints
- `GET /` - Check if the API is alive
- `POST /items/` - Add a new item to the store. Pass `name`, `price`, and `quantity`.
- `GET /items/` - List all items.
- `POST /sell/` - Sell an item. Pass `item_id`, `quantity`
    and optionally `discount_percentage` between 0 and 100 inclusive.
    It will decrease the stock.

