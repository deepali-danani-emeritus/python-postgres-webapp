def greet(name, greeting="Hello"):
    return f"{greeting} {name}!"

def create_user(email, role="employee", is_active=True):
    return {
        "email": email,
        "role": role,
        "is_active": is_active
    }

# Call with all parameters
print(greet("Alice", "Hi"))

# Call with some default parameters
print(greet("Bob"))

# Call with different defaults
print(create_user("alice@company.com", "admin"))
print(create_user("bob@company.com"))