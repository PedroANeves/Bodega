from pydantic import BaseModel


class ItemCreate(BaseModel):
    name: str
    price: float
    quantity: int


class SellItem(BaseModel):
    item_id: int
    quantity: int
