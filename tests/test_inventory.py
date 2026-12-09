import pytest

from shop.inventory import low_stock, restock


def test_low_stock_lists_products_below_threshold():
    stock = {"apple": 2, "pear": 10, "plum": 4}
    assert low_stock(stock) == ["apple", "plum"]


def test_restock_adds_amount_to_existing_product():
    stock = {"apple": 2, "pear": 10}
    assert restock(stock, "apple", 5) == {"apple": 7, "pear": 10}


def test_restock_adds_new_product_with_amount_as_quantity():
    stock = {"apple": 2}
    assert restock(stock, "plum", 4) == {"apple": 2, "plum": 4}


def test_restock_with_zero_amount_leaves_quantity_unchanged():
    stock = {"apple": 2}
    assert restock(stock, "apple", 0) == {"apple": 2}


def test_restock_updates_and_returns_the_same_dict():
    stock = {"apple": 2}
    result = restock(stock, "apple", 3)
    assert result is stock
    assert stock == {"apple": 5}


def test_restock_with_non_numeric_amount_raises_type_error():
    stock = {"apple": 2}
    with pytest.raises(TypeError):
        restock(stock, "apple", "five")
