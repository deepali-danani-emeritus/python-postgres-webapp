# Example 1: .get() method (safer than [key])
user = {
    "name": "Alice",
    "age": 30,
    "email": "alice@company.com"
}

print(f"Name: {user.get('name')}")
print(f"Phone: {user.get('phone')}")          # None (doesn't exist)
print(f"Phone with default: {user.get('phone', 'N/A')}")

print("\n---\n")

# Example 2: .setdefault() (get or set)
config = {"debug": True}

print(f"Debug: {config.setdefault('debug', False)}")      # Already exists, returns True
print(f"Timeout: {config.setdefault('timeout', 30)}")     # Doesn't exist, sets to 30
print(f"Config after setdefault: {config}")

print("\n---\n")

# Example 3: .update() (merge dictionaries)
user1 = {"name": "Alice", "age": 30}
user2 = {"email": "alice@company.com", "role": "admin"}

user1.update(user2)
print(f"After merging: {user1}")

print("\n---\n")

# Example 4: .pop() (remove and return)
user = {"name": "Alice", "age": 30, "email": "alice@company.com"}

removed_email = user.pop("email")
print(f"Removed email: {removed_email}")
print(f"User after pop: {user}")