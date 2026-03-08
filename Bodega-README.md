# Bodega

Welcome to the Bodega project! This is the backend for our store. The cashiers use the frontend to call this API.

## How to run
Make sure you have python installed. Then install the requirements:
`pip install fastapi uvicorn sqlalchemy pydantic`

To start the server, just run:
`uvicorn main:app --reload`

## Database
We use SQLite because it's easy. When you run the app, it will create a file called `bodega.db`.
**IMPORTANT:** If the database gets corrupted or you want to start over, just delete `bodega.db` and restart the server. It will create a fresh one!

## Endpoints
- `GET /` - Check if the API is alive
- `POST /items/` - Add a new item to the store. Pass `name`, `price`, and `quantity`.
- `GET /items/` - List all items.
- `POST /sell/` - Sell an item. Pass `item_id` and `quantity`. It will decrease the stock.

## Notes
- Do not change the `db_session` global variable, it breaks the app if you do.
- We put everything in `main.py` so it's easy to find things. No need to jump between files!

