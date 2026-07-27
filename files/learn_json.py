import json

# Method 1: Read JSON file
print("Method 1: Read JSON file")
with open("files/config.json") as f:
    config = json.load(f)  # Load JSON into dict

print(f"Database URL: {config['database_url']}")
print(f"API Port: {config['api_port']}")
print(f"Debug mode: {config['debug']}")
print(f"Allowed origins: {config['allowed_origins']}")
print(f"SSO enabled: {config['features']['sso_enabled']}")

print("\n---\n")

# Method 2: Pretty print the entire config
print("Method 2: Pretty print JSON")
with open("files/config.json") as f:
    config = json.load(f)

print(json.dumps(config, indent=2))

print("\n---\n")

# Method 3: Parse JSON string
print("Method 3: Parse JSON string")
json_string = '{"name": "Alice", "age": 30, "email": "alice@company.com"}'
data = json.loads(json_string)  # loads() for strings, load() for files

print(f"Name: {data['name']}")
print(f"Age: {data['age']}")
print(f"Email: {data['email']}")