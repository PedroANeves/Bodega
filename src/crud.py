from src.models import Item


def get_all_items(db):
    items = db.query(Item).all()
    return items
