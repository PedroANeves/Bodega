from fastapi import FastAPI

from src.routers import items, sales

app = FastAPI(title="Bodega API")


app.include_router(items.router)
app.include_router(sales.router)


@app.get("/")
def read_root():
    return {"message": "Welcome to Bodega API"}
