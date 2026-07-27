def process_data(*args, **kwargs):
    print("Positional arguments (*args):")
    for arg in args:
        print(f"  {arg}")
    
    print("\nKeyword arguments (**kwargs):")
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

# Call with both
process_data("Alice", "Bob", "Charlie", age=30, department="IT", salary=50000)

print("\n---\n")

# More practical example
def create_user(*roles, **profile):
    return {
        "roles": roles,
        "profile": profile
    }

user = create_user("admin", "editor", name="Alice", email="alice@company.com", country="USA")
print(f"User: {user}")