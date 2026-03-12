from fastapi import FastAPI

from src.database import engine
from src.models import Base
from src.routers import items

# create tables
Base.metadata.create_all(bind=engine)

# --- APP ---
app = FastAPI(title="Bodega API")


app.include_router(items.router)


@app.get("/")
def read_root():
    return {"message": "Welcome to Bodega API"}
