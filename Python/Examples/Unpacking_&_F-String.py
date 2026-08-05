#Basic & Extended Unpacking
point = (10, 20, 30)
x, y, z = point  #Exact matching: 10, 20, 30

numbers = [1, 2, 3, 4, 5, 6]
first, second, *middle, last = numbers
print(f"First: {first}, Second: {second}, Last: {last}")
print(f"Middle list: {middle}")  # [3, 4, 5]

#Unpacking dictionaries / merging with 
defaults = {"theme": "dark", "notifications": True}
user_settings = {"notifications": False, "font_size": 14}
merged = {**defaults, **user_settings}  #Overwrites matching keys
print(f"Merged config: {merged}")

#Advanced f-Strings
name = "alexander"
price = 1234.5678
ratio = 0.752

#Case formatting & Slicing inside expressions
print(f"User: {name.capitalize()} | Initial: {name[0].upper()}")

#Number Formatting (Decimals, Thousands Separator, Percentages)
print(f"Price: ${price:,.2f}")       #Output: $1,234.57
print(f"Success Rate: {ratio:.1%}")  #Output: 75.2%

#Alignment & Padding: < (left), > (right), ^ (center)
print(f"{'ITEM':<10} | {'QTY':^5} | {'PRICE':>8}")
print(f"{'Apples':<10} | {5:^5} | {f'${2.50}':>8}")

#Self-documenting expressions with = (Python 3.8+)
a, b = 15, 30
print(f"{a=}, {b=}, {a+b=}")  #Output: a=15, b=30, a+b=45