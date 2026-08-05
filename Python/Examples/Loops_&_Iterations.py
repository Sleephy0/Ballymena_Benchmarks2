#Range(start, stop, step) -> stop is exclusive
for i in range(1, 6):
    print(f"Count: {i}")

#Iterating Over Lists 
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit.capitalize()}")

for fruit in fruits:
    print(fruit.upper()) 

websites = ["Youtube", "Reddit", "Facebook"]
for site in websites:
    print(f"Website: {site}")

#Iterating Over Dictionaries
scores = {"Alice": 90, "Bob": 85, "Charlie": 92}
for name, score in scores.items():
    print(f"{name} scored {score}")

#While Loop with break and continue
count = 0
while count < 10:
    count += 1
    if count == 3:
        continue  # Skip 3
    if count == 7:
        break     # Stop loop at 7
    print(f"While loop count: {count}")