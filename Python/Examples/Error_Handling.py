#Basic Try-Except Block
try:
    number = int("abc")  # Raises ValueError
except ValueError as e:
    print(f"Caught Value Error: {e}")

#Catching Multiple Specific Exceptions
try:
    data = {"a": 10}
    result = data["b"] / 0
except KeyError as e:
    print(f"Missing key in dictionary: {e}")
except ZeroDivisionError as e:
    print(f"Cannot divide by zero: {e}")

#Full Structure: try, except, else, finally
def divide_numbers(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Division by zero is undefined.")
    except TypeError:
        print("Error: Both inputs must be numbers.")
    else:
        # Runs ONLY if no exceptions were raised
        print(f"Calculation successful! Result: {result}")
        return result
    finally:
        # Runs ALWAYS (e.g., for cleanup like closing files or connections)
        print("Execution of divide_numbers completed.")

divide_numbers(10, 2)
print("-" * 30)
divide_numbers(10, 0)

#Raising Custom Exceptions
def set_user_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    if age > 120:
        raise ValueError("Unrealistic age provided.")
    print(f"User age set to: {age}")

try:
    set_user_age(-5)
except ValueError as err:
    print(f"Validation Failed: {err}")