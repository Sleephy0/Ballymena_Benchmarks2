"""
CHALLENGE 1: Employee Data Cleanup & Filter
Given the raw employee dataset below:
raw_data = {
    "emp_id": [101, 102, 103, 104, 105],
    "name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "department": ["HR", "Engineering", "Engineering", "HR", "Sales"],
    "salary": [65000, 95000, 110000, 58000, 72000],
    "years_exp": [3, 5, 8, 2, 4]
}

1. Create a pandas DataFrame from `raw_data`.
2. Filter for employees who work in "Engineering" OR have a salary greater than $70,000.
3. Calculate and print the average salary for each department using groupby().
4. Add a new column `salary_per_year_exp` (salary divided by years_exp) rounded to 2 decimal places.
"""

import pandas as pd