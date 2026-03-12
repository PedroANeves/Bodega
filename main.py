from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from src import crud, errors
from src.database import engine, get_db
from src.models import Base
from src.schemas import ItemCreate, SellItem

# create tables
Base.metadata.create_all(bind=engine)

# --- APP ---
app = FastAPI(title="Bodega API")


@app.get("/")
def read_root():
    return {"message": "Welcome to Bodega API"}


@app.post("/items/")
def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    try:
        new_item = crud.create_item(item, db)
    except errors.ItemAlreadyExistsError as e:
        raise HTTPException(
            status_code=400, detail="Item already exists"
        ) from e
    return new_item


@app.get("/items/")
def get_items(db: Session = Depends(get_db)):
    items = crud.get_all_items(db)
    return items


@app.post("/sell/")
def sell_item(sell_info: SellItem, db: Session = Depends(get_db)):
    try:
        info = crud.sell_item(sell_info, db)
    except errors.ItemNotFoundError as e:
        raise HTTPException(status_code=404, detail="Item not found") from e
    except errors.NotEnoughStockError:
        return {"error": "Not enough stock!"}
    return info
