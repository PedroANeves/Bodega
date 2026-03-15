from pydantic import BaseModel, Field


class ItemCreate(BaseModel):
    name: str
    price: float
    quantity: int


class SellItem(BaseModel):
    item_id: int
    quantity: int
    discount_percentage: int = Field(default=0, ge=0, le=100)


class Report(BaseModel):
    total_revenue: float
    total_discounts_given: float
