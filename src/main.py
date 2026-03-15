from fastapi import FastAPI

from src.routers import items

app = FastAPI(title="Bodega API")


app.include_router(items.router)


@app.get("/")
def read_root():
    return {"message": "Welcome to Bodega API"}
