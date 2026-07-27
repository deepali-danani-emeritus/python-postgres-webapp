def greet(first_name, last_name):
    return f"Hello {first_name} {last_name}!"

def add(a, b):
    return a + b

def check_age(age):
    if age >= 18:
        return "Adult"
    else:
        return "Minor"

# Call functions
print(greet("John", "Doe"))
print(add(5, 10))
print(check_age(25))