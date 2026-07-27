# Create a list
employees = ["Alice", "Bob", "Charlie"]

# Access items by index
print(f"First employee: {employees[0]}")
print(f"Last employee: {employees[-1]}")  # -1 means last item

# Get list length
print(f"Total employees: {len(employees)}")

# Add items
employees.append("David")
print(f"After adding David: {employees}")

# Insert at specific position
employees.insert(1, "Eve")  # Insert at index 1
print(f"After inserting Eve: {employees}")

# Remove items
employees.remove("Charlie")  # Remove by value
print(f"After removing Charlie: {employees}")

# Change item
employees[0] = "Alicia"
print(f"After renaming: {employees}")

# Loop through list
print("\nAll employees:")
for emp in employees:
    print(f"  - {emp}")