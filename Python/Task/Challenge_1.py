"""
CAPSTONE CHALLENGE 1: E-Commerce Order Processor
Skills Tested: Dictionaries, Loops, Error Handling, Pandas, f-Strings

Scenario:
You have a raw stream of orders from an API, but some entries contain corrupted data.

Raw Data:
raw_orders = [
    {"order_id": 1001, "customer": "Alice", "item": "Laptop", "price": "999.99", "qty": 1},
    {"order_id": 1002, "customer": "Bob", "item": "Mouse", "price": "INVALID", "qty": 2},
    {"order_id": 1003, "customer": "Charlie", "item": "Keyboard", "price": "49.99", "qty": "3"},
    {"order_id": 1004, "customer": "David", "item": "Monitor", "price": "199.99", "qty": -1},
    {"order_id": 1005, "customer": "Eva", "item": "Mouse", "price": "25.50", "qty": 4},
]

Tasks:
1. Data Sanitization: Loop through `raw_orders` and parse them safely using try-except.
   - Ignore orders where `price` cannot be converted to float OR `qty` <= 0.
   - Convert valid `price` to float and `qty` to int.
2. Analytics with Pandas:
   - Load valid orders into a Pandas DataFrame.
   - Add a column `total_spent` (`price` * `qty`).
   - Group by `item` to calculate total revenue generated per product.
3. Reporting:
   - Print a padded formatted receipt-style report showing item breakdown and grand total.
"""

import pandas as pd

raw_orders = [
    {"order_id": 1001, "customer": "Alice", "item": "Laptop", "price": "999.99", "qty": 1},
    {"order_id": 1002, "customer": "Bob", "item": "Mouse", "price": "INVALID", "qty": 2},
    {"order_id": 1003, "customer": "Charlie", "item": "Keyboard", "price": "49.99", "qty": "3"},
    {"order_id": 1004, "customer": "David", "item": "Monitor", "price": "199.99", "qty": -1},
    {"order_id": 1005, "customer": "Eva", "item": "Mouse", "price": "25.50", "qty": 4},
]