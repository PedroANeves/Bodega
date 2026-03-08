# Refactoring & Implementation Plan

Hey there! I saw you picked up BOD-402. Before you jump in and just add more code to `main.py`, let's use this as an opportunity to pay off some technical debt. The current codebase is a bit of a spaghetti monster.

Here is a suggested approach to tackle this safely and cleanly:

## Phase 1: Establish a Safety Net
Right now, we have zero tests. If you change how the database works, you won't know if you broke the `/sell/` endpoint until QA (or a customer) yells at you.
- **Action:** Write End-to-End (E2E) tests for the existing endpoints using FastAPI's `TestClient`.
- **Tip:** You'll need a way to override the database for testing so you don't write to the real `bodega.db`. This might be tricky with how the DB is currently set up (hint: look at how the session is instantiated).

## Phase 2: Refactor (Separate Concerns)
Once you have tests passing, start breaking `main.py` apart. Do not add the new feature yet!
- **Action:** Move things into a proper directory structure.
  - `database.py`: Engine and Session setup.
  - `models.py`: SQLAlchemy models.
  - `schemas.py`: Pydantic models.
  - `crud.py` or `services/`: Business logic and database queries.
  - `routers/`: FastAPI endpoints.
- **Action:** Fix the database session management. Use FastAPI's `Depends(get_db)` to inject the session into your routes. This will make unit testing much easier.

## Phase 3: Database Design for the New Feature
Currently, we only track `Items`. To track sales and discounts over time, modifying the `Item` table isn't enough.
- **Action:** Think about adding a `Sale` or `Transaction` table. What fields should it have? `item_id`, `quantity_sold`, `sale_price`, `discount_applied`, `timestamp`?
- **Tip:** Write a migration script (or just drop the DB and let SQLAlchemy recreate it, since we are still early stage, but consider how you'd do it with Alembic in the future).

## Phase 4: Implement the Feature
Now that the code is clean and you have a new table for sales:
- **Action:** Write a failing test for the new discount logic.
- **Action:** Update the `/sell/` endpoint and implement the `/sales_report/` endpoint.
- **Action:** Make sure your tests pass!

Good luck! Let me know if you want to bounce ideas off me regarding the database schema.

