"""
CHALLENGE 1: Safe Number Input Parser
Write a function `get_positive_integer(prompt)` that:
1. Prompts the user for input.
2. Converts the input to an integer.
3. If conversion fails (ValueError), print "Invalid integer! Try again." and prompt again using a loop.
4. If integer is <= 0, raise a custom exception / message: "Must be greater than 0!" and prompt again.
5. Returns the valid positive integer once entered.
"""
