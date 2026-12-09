import pytest

from shop.pricing import apply_discount, average_price, cart_total


def test_cart_total_sums_price_times_quantity():
    items = [{"price": 10.0, "qty": 2}, {"price": 5.0, "qty": 1}]
    assert cart_total(items) == 25.0


def test_cart_total_of_empty_cart_is_zero():
    assert cart_total([]) == 0


def test_apply_discount_takes_percentage_off():
    assert apply_discount(200.0, 25) == 150.0


def test_average_price_returns_mean_of_unit_prices():
    items = [{"price": 10.0, "qty": 1}, {"price": 20.0, "qty": 1}, {"price": 30.0, "qty": 1}]
    assert average_price(items) == 20.0


def test_average_price_ignores_quantity():
    items = [{"price": 10.0, "qty": 5}, {"price": 20.0, "qty": 1}]
    assert average_price(items) == 15.0


def test_average_price_of_single_item_is_its_price():
    assert average_price([{"price": 7.5, "qty": 3}]) == 7.5


def test_average_price_counts_zero_price_items():
    items = [{"price": 0.0, "qty": 1}, {"price": 10.0, "qty": 1}]
    assert average_price(items) == 5.0


def test_average_price_of_empty_list_raises():
    with pytest.raises(ZeroDivisionError):
        average_price([])
