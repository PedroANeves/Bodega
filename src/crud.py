from sqlalchemy import func
from sqlalchemy.orm import Session

from src import errors
from src.models import Item, Sale
from src.schemas import ItemCreate, Report, SellItem


def get_all_items(db: Session) -> list[Item]:
    items = db.query(Item).all()
    return items


def create_item(item: ItemCreate, db: Session) -> Item:
    existing_item = db.query(Item).filter(Item.name == item.name).first()
    if existing_item:
        raise errors.ItemAlreadyExistsError

    new_item = Item(name=item.name, price=item.price, quantity=item.quantity)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item


def sell_item(sell_info: SellItem, db: Session) -> dict[str, str | int]:
    item = db.query(Item).filter(Item.id == sell_info.item_id).first()

    if not item:
        raise errors.ItemNotFoundError

    if item.quantity < sell_info.quantity:
        raise errors.NotEnoughStockError

    item.quantity -= sell_info.quantity

    sale = Sale(
        item_id=item.id,
        price=item.price,
        quantity=sell_info.quantity,
        discount_percentage=sell_info.discount_percentage,
    )
    db.add(sale)
    db.commit()
    db.refresh(sale)

    return {
        "message": f"Sold {sell_info.quantity} of {item.name}",
        "remaining_stock": item.quantity,
    }


def get_sales_report(db: Session) -> Report:
    revenue = db.query(func.sum(Sale.price * Sale.quantity)).scalar() or 0.0

    discounts = (
        db.query(
            func.sum(
                Sale.price * Sale.quantity * (Sale.discount_percentage / 100)
            )
        ).scalar()
        or 0.0
    )

    return Report(
        total_revenue=round(revenue, 2),
        total_discounts_given=round(discounts, 2),
    )
