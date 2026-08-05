#Lists (Ordered, Mutable, Allows Duplicates)
fruits = ["apple", "banana", "cherry"]
fruits.append("orange")         #Add item to end
fruits.insert(1, "mango")       #Insert at specific index
fruits.remove("banana")         #Remove by value
popped = fruits.pop()           #Remove and return last item

print(f"List: {fruits}")
print(f"Popped item: {popped}")

#Dictionaries (Key-Value Pairs, Mutable, Unique Keys)
user = {
    "name": "Alex",
    "age": 28,
    "skills": ["Python", "SQL"]
}

user["email"] = "alex@example.com"  #Add new key-value pair
user["age"] = 29                    #Update existing key

#Safe accessing using .get() (avoids KeyError if key doesn't exist)
role = user.get("role", "Standard User")  #Default value if not found

print(f"User Name: {user['name']}")
print(f"Role: {role}")
print(f"Keys: {list(user.keys())}")
print(f"Values: {list(user.values())}")

#Tuples (Ordered, Immutable)
coordinates = (10.0, 20.0)
# coordinates[0] = 15.0  #Raises TypeError (tuples cannot be modified)
x, y = coordinates      #Tuple unpacking
print(f"X: {x}, Y: {y}")

#Sets (Unordered, Mutable, NO Duplicates)
numbers = {1, 2, 2, 3, 4, 4, 5}  #Duplicates automatically removed
numbers.add(6)
print(f"Unique Set: {numbers}")  #Output: {1, 2, 3, 4, 5, 6}

#Set operations (Intersection & Union)
team_a = {"Python", "Git", "Docker"}
team_b = {"Python", "Linux", "SQL"}

common_skills = team_a.intersection(team_b)  #{"Python"}
all_skills = team_a.union(team_b)            #Combine both without duplicates
print(f"Common: {common_skills}")

#List Comprehension
numbers = [1, 2, 3, 4, 5]
squared = []
for num in numbers:
    squared.append(num ** 2)

squared = [num ** 2 for num in numbers]
print(f"Squared: {squared}")