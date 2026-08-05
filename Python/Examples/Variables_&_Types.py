age = 25              # int
price = 19.99         # float
name = "Alex"         # str
is_student = True     # bool

print(type(age))      # <class 'int'>
print(type(price))    # <class 'float'>

str_age = str(age)    # Convert int to str
float_age = float(age) # Convert int to float

greeting = f"Hello, my name is {name} and I am {age} years old."
print(greeting)