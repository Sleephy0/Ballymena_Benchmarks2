"""
CHALLENGE 2: Robust Dictionary & List Lookup
Given the configuration structure:
config = {
    "server": "localhost",
    "ports": [8000, 8080, 9000]
}

Write a function `get_port_value(data_dict, key, index)` that:
1. Tries to retrieve the list at `data_dict[key]` and return element at `index`.
2. Handles `KeyError` gracefully (e.g., "Key not found in dictionary").
3. Handles `IndexError` gracefully (e.g., "Index out of range for the list").
4. Handles `TypeError` if `data_dict[key]` is not list-like or index isn't an integer.
5. Uses the `else` block to return the retrieved value if successful.
"""