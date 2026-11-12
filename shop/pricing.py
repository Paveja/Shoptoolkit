"""Pricing helpers for the shop toolkit."""


def apply_discount(price, percent):
    """Return the price after a percentage discount."""
    return price - (price * percent / 100)


def cart_total(items):
    """Return the sum of price * qty for items like {"price": 10.0, "qty": 2}."""
    return sum(item["price"] * item["qty"] for item in items)


def average_price(items):
    """Return the average unit price across the items."""
    return sum(item["price"] for item in items) / len(items)
