"""
CHALLENGE 2: Missing Data Handling & Export
Given data with missing values:
missing_data = {
    "product": ["Widget A", "Widget B", "Widget C", "Widget D"],
    "price": [10.0, None, 15.5, None],
    "sales_qty": [100, 200, None, 50]
}

1. Convert `missing_data` into a DataFrame.
2. Fill missing `price` values with the average price of existing products.
3. Drop any rows where `sales_qty` is missing.
4. Calculate a total `revenue` column (`price` * `sales_qty`).
"""

import pandas as pd