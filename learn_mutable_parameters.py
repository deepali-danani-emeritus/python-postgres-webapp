# Example 1: Mutable parameter (LIST)
def add_employee(employees, name):
    employees.append(name)
    print(f"Inside function: {employees}")

employees = ["Alice", "Bob"]
print(f"Before: {employees}")
add_employee(employees, "Charlie")
print(f"After: {employees}")

print("\n---\n")

# Example 2: Immutable parameter (INT)
def increment_age(age):
    age = age + 1
    print(f"Inside function: {age}")

my_age = 30
print(f"Before: {my_age}")
increment_age(my_age)
print(f"After: {my_age}")