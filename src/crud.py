from src import errors
from src.models import Item


def get_all_items(db):
    items = db.query(Item).all()
    return items


def create_item(item, db):
    # check if item exists
    existing_item = db.query(Item).filter(Item.name == item.name).first()
    if existing_item:
        raise errors.ItemAlreadyExistsError

    new_item = Item(name=item.name, price=item.price, quantity=item.quantity)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item
