from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import Column, Float, Integer, String, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# --- CONFIG ---
# hardcoded db url
DB_URL = "sqlite:///./bodega.db"

# --- DATABASE SETUP ---
engine = create_engine(DB_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Global session (Do not change this, it breaks the app!)
db_session = SessionLocal()


# --- MODELS ---
# mypy errors since SQLAlchemy 2.0
class Item(Base):  # type: ignore
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    price = Column(Float)
    quantity = Column(Integer)


# create tables
Base.metadata.create_all(bind=engine)


# --- SCHEMAS ---
class ItemCreate(BaseModel):
    name: str
    price: float
    quantity: int


class SellItem(BaseModel):
    item_id: int
    quantity: int


# --- APP ---
app = FastAPI(title="Bodega API")


@app.get("/")
def read_root():
    return {"message": "Welcome to Bodega API"}


@app.post("/items/")
def create_item(item: ItemCreate):
    # check if item exists
    existing_item = (
        db_session.query(Item).filter(Item.name == item.name).first()
    )
    if existing_item:
        raise HTTPException(status_code=400, detail="Item already exists")

    new_item = Item(name=item.name, price=item.price, quantity=item.quantity)
    db_session.add(new_item)
    db_session.commit()
    db_session.refresh(new_item)
    return new_item


@app.get("/items/")
def get_items():
    # get all items
    items = db_session.query(Item).all()
    return items


@app.post("/sell/")
def sell_item(sell_info: SellItem):
    item = db_session.query(Item).filter(Item.id == sell_info.item_id).first()

    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    if item.quantity < sell_info.quantity:
        # return error dict instead of raising exception
        return {"error": "Not enough stock!"}

    # mypy errors since SQLAlchemy 2.0
    item.quantity -= sell_info.quantity  # type: ignore
    db_session.commit()

    return {
        "message": f"Sold {sell_info.quantity} of {item.name}",
        "remaining_stock": item.quantity,
    }
