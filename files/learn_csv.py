import csv

# Method 1: Using csv.reader (returns rows as lists)
print("Method 1: csv.reader")
with open("files/bulk_employees.csv") as f:
    reader = csv.reader(f)
    header = next(reader)  # Get header row
    print(f"Headers: {header}")
    
    for row in reader:
        print(f"Row: {row}")

print("\n---\n")

# Method 2: Using csv.DictReader (returns rows as dictionaries) - BETTER!
print("Method 2: csv.DictReader (RECOMMENDED)")
with open("files/bulk_employees.csv") as f:
    reader = csv.DictReader(f)
    
    for row in reader:
        print(f"Name: {row['name']}, Age: {row['age']}, Email: {row['email']}")

print("\n---\n")

# Method 3: Parse into a list of dictionaries (most useful)
print("Method 3: Parse into list of dicts")
employees = []

with open("files/bulk_employees.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        employees.append(row)

print(f"Total employees: {len(employees)}")
print("\nAll employees:")
for emp in employees:
    print(f"  - {emp['name']} ({emp['age']} years old) - {emp['email']}")