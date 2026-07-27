import csv

# Data to write
employees = [
    {"name": "Frank", "age": "26", "email": "frank@company.com", "role": "user", "department": "Sales"},
    {"name": "Grace", "age": "29", "email": "grace@company.com", "role": "manager", "department": "IT"},
    {"name": "Henry", "age": "33", "email": "henry@company.com", "role": "admin", "department": "Finance"}
]

# Write to CSV file
with open("files/new_employees.csv", "w", newline="") as f:
    fieldnames = ["name", "age", "email", "role", "department"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    
    writer.writeheader()  # Write header row
    writer.writerows(employees)  # Write data rows

print("CSV file created!")

# Verify by reading it back
print("\nContent of new_employees.csv:")
with open("files/new_employees.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f"  - {row['name']}: {row['email']}")