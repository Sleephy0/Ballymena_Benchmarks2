"""
CHALLENGE 1: Data Record Unpacking
Given a user record from a database query:
record = ("USR-9021", "Jane", "Doe", 29, "Engineer", "Remote", "Active")

1. Unpack the tuple so that:
   - `user_id` gets "USR-9021"
   - `first_name` and `last_name` get "Jane" and "Doe"
   - `age` gets 29
   - `metadata` collects all remaining trailing values ("Engineer", "Remote", "Active") into a list.
2. Print a single formatted line using an f-string:
   "User USR-9021: Jane Doe (Age: 29) | Tags: ['Engineer', 'Remote', 'Active']"
"""