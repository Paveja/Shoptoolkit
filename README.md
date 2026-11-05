# Shop Toolkit

Small helpers for a shop back office: pricing, stock levels and a tiny user lookup server.

## Layout

- `shop/pricing.py` - discounts, cart totals, average price
- `shop/inventory.py` - low stock report, restocking
- `server/` - user lookup server (Node)
- `tests/` - pytest tests

## Run the tests

Python 3.9 or newer is required.

```
pip install -r requirements.txt
pytest
```
