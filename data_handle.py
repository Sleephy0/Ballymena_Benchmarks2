import csv # Imports CSV module to work with CSV files

file_path = "data/fintech_data.csv" # Stores the file path of the file to a variable to work with

# --- READING THE CSV ---

# Opens the CSV file in read mode ('r') using UTF-8 encoding and safely handles closing it when done
with open(file_path, mode="r", encoding="utf-8") as file:
    reader = csv.reader(file)  # Creates a reader object that parses lines from the opened CSV file
    for row in reader:  # Starts a loop to iterate through every single row in the CSV file
        print(row)  # Prints the current row as a Python list of strings to the console

# --- WRITING / APPENDING A NEW ROW ---

# Creates a list of strings representing the data values for a brand-new row of data
new_row = ["2026-08-05 15:00:00", "76.50", "2010.00", "3.15"]

# Opens the CSV file in append mode ('a') so new data adds to the bottom without overwriting existing data
with open(file_path, mode="a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)  # Creates a writer object that allows writing formatted data into the CSV file
    writer.writerow(new_row)  # Appends the new_row list as a single formatted row at the end of the file