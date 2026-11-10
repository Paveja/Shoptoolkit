from shop.inventory import low_stock


def test_low_stock_lists_products_below_threshold():
    stock = {"apple": 2, "pear": 10, "plum": 4}
    assert low_stock(stock) == ["apple", "plum"]
