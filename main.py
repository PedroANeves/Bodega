from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from src import crud
from src.database import engine, get_db
from src.models import Base, Item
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
    # check if item exists
    existing_item = db.query(Item).filter(Item.name == item.name).first()
    if existing_item:
        raise HTTPException(status_code=400, detail="Item already exists")

    new_item = Item(name=item.name, price=item.price, quantity=item.quantity)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item


@app.get("/items/")
def get_items(db: Session = Depends(get_db)):
    items = crud.get_all_items(db)
    return items


@app.post("/sell/")
def sell_item(sell_info: SellItem, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == sell_info.item_id).first()

    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    if item.quantity < sell_info.quantity:
        # return error dict instead of raising exception
        return {"error": "Not enough stock!"}

    # mypy errors since SQLAlchemy 2.0
    item.quantity -= sell_info.quantity  # type: ignore
    db.commit()

    return {
        "message": f"Sold {sell_info.quantity} of {item.name}",
        "remaining_stock": item.quantity,
    }
