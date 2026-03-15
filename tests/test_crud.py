import pytest

from src import crud, errors
from src.schemas import ItemCreate, SellItem


def test_get_all_items(db_session):
    crud.create_item(ItemCreate(name="a", price=1.00, quantity=1), db_session)
    crud.create_item(ItemCreate(name="b", price=1.00, quantity=1), db_session)
    crud.create_item(ItemCreate(name="c", price=1.00, quantity=1), db_session)

    items = crud.get_all_items(db_session)

    assert len(items) == 3


def test_create_item(db_session):
    apple_in = ItemCreate(name="Apple", price=1.50, quantity=10)

    apple = crud.create_item(apple_in, db_session)

    assert apple.id is not None


def test_create_item_duplicate_raises_error(db_session):
    crud.create_item(
        ItemCreate(name="Apple", price=1.00, quantity=1), db_session
    )

    another_apple_in = ItemCreate(name="Apple", price=1.50, quantity=10)

    with pytest.raises(errors.ItemAlreadyExistsError):
        crud.create_item(another_apple_in, db_session)


def test_sell_item(db_session):
    apple = crud.create_item(
        ItemCreate(name="Apple", price=1.50, quantity=10), db_session
    )
    item_info = SellItem(item_id=apple.id, quantity=1)

    result = crud.sell_item(item_info, db_session)

    assert result["message"] == "Sold 1 of Apple"
    assert result["remaining_stock"] == 9


def test_sell_item_missing_item_raises_error(db_session):
    with pytest.raises(errors.ItemNotFoundError):
        crud.sell_item(SellItem(item_id=-1, quantity=1), db_session)


def test_sell_item_no_stock_raises_error(db_session):
    apple = crud.create_item(
        ItemCreate(name="Apple", price=1.50, quantity=10), db_session
    )
    item_info = SellItem(item_id=apple.id, quantity=100)

    with pytest.raises(errors.NotEnoughStockError):
        crud.sell_item(item_info, db_session)


def test_get_sales_report_with_no_sales(db_session):
    report = crud.get_sales_report(db_session)

    assert report.total_revenue == 0.0
    assert report.total_discounts_given == 0.0


def test_get_sales_report(db_session): ...
