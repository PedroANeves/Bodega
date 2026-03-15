import pytest
from pydantic import ValidationError

from src.schemas import SellItem


def test_sell_item_default_discount_is_zero():
    item = SellItem(item_id=1, quantity=1)

    assert item.discount_percentage == 0


def test_sell_item_with_discount():
    item = SellItem(item_id=1, quantity=1, discount_percentage=50)

    assert item.discount_percentage == 50


def test_sell_item_discount_too_low():
    with pytest.raises(ValidationError) as e_info:
        SellItem(item_id=1, quantity=1, discount_percentage=-1)

    assert "Input should be greater than or equal to 0" in str(e_info.value)


def test_sell_item_discount_too_high():
    with pytest.raises(ValidationError) as e_info:
        SellItem(item_id=1, quantity=1, discount_percentage=101)

    assert "Input should be less than or equal to 100" in str(e_info.value)
