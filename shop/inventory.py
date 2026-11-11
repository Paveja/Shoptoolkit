"""Stock level helpers for the shop toolkit."""


def low_stock(stock, threshold=5):
    """Return the names of products with a quantity below the threshold."""
    return sorted(name for name, qty in stock.items() if qty < threshold)
