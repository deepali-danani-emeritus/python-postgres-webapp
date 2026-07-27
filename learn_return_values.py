# Immutable - use return
def increment_age(age):
    return age + 1

# Mutable - direct modification (no return needed)
def add_employee(employees, name):
    employees.append(name)

# Mutable - with return (best practice)
def add_employee_v2(employees, name):
    employees.append(name)
    return employees

# Test immutable
my_age = 30
my_age = increment_age(my_age)
print(f"New age: {my_age}")

# Test mutable (direct)
employees = ["Alice"]
add_employee(employees, "Bob")
print(f"Employees: {employees}")

# Test mutable (with return - clearer)
team = ["John"]
team = add_employee_v2(team, "Sarah")
print(f"Team: {team}")