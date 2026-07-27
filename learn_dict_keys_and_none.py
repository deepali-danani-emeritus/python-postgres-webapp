# Example 1: Different key types
mixed_dict = {
    "string_key": "value1",
    123: "value2",
    (1, 2): "value3",
    True: "value4"
}

print("Mixed key types:")
for key, value in mixed_dict.items():
    print(f"  {key} ({type(key).__name__}): {value}")

print("\n---\n")

# Example 2: None as value
user = {
    "name": "Alice",
    "age": 30,
    "phone": None,              # Unknown phone
    "address": None             # Address not provided
}

print("User with None values:")
for key, value in user.items():
    print(f"  {key}: {value}")

print("\n---\n")

# Example 3: None as key
config = {
    None: "default_value",
    "debug": True,
    "timeout": 30
}

print(f"Default config: {config[None]}")
print(f"Debug config: {config['debug']}")