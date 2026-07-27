# Create a dictionary
user = {
    "name": "Alice",
    "age": 30,
    "email": "alice@company.com",
    "role": "admin"
}

# Access items by key
print(f"Name: {user['name']}")
print(f"Email: {user['email']}")

# Get all keys
print(f"\nKeys: {user.keys()}")

# Get all values
print(f"Values: {user.values()}")

# Add new key-value pair
user["phone"] = "555-1234"
print(f"\nAfter adding phone: {user}")

# Change value
user["age"] = 31
print(f"After updating age: {user}")

# Remove key-value pair
del user["role"]
print(f"After removing role: {user}")

# Check if key exists
if "email" in user:
    print(f"\nEmail exists: {user['email']}")

# Loop through dictionary
print("\nAll user data:")
for key, value in user.items():
    print(f"  {key}: {value}")