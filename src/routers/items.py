from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src import crud, errors
from src.dependencies import get_db
from src.schemas import ItemCreate, SellItem

router = APIRouter(tags=["Inventory"])


@router.post("/items/")
def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    try:
        new_item = crud.create_item(item, db)
    except errors.ItemAlreadyExistsError as e:
        raise HTTPException(
            status_code=400, detail="Item already exists"
        ) from e
    return new_item


@router.get("/items/")
def get_items(db: Session = Depends(get_db)):
    items = crud.get_all_items(db)
    return items


@router.post("/sell/")
def sell_item(sell_info: SellItem, db: Session = Depends(get_db)):
    try:
        info = crud.sell_item(sell_info, db)
    except errors.ItemNotFoundError as e:
        raise HTTPException(status_code=404, detail="Item not found") from e
    except errors.NotEnoughStockError:
        return {"error": "Not enough stock!"}
    return info
