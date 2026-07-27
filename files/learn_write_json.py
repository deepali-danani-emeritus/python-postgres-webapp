import json

# Data to write
procurement_request = {
    "id": "proc-123",
    "organization_id": "org-456",
    "bucket_id": "bucket-pro",
    "quantity": 1000,
    "status": "submitted",
    "requested_by": "alice@company.com",
    "integration_config": {
        "sso_enabled": True,
        "sso_provider": "azure_ad",
        "lms_type": "cornerstone",
        "lti_enabled": True,
        "scim_enabled": True
    },
    "submitted_at": "2024-01-15T10:30:00"
}

# Write to JSON file
with open("files/procurement_request.json", "w") as f:
    json.dump(procurement_request, f, indent=2)

print("JSON file created!")

# Verify by reading it back
print("\nContent of procurement_request.json:")
with open("files/procurement_request.json") as f:
    data = json.load(f)
    print(json.dumps(data, indent=2))

print("\n---\n")

# Convert Python object to JSON string
print("Convert to JSON string:")
json_string = json.dumps(procurement_request, indent=2)
print(f"Type: {type(json_string)}")
print(f"String: {json_string[:100]}...")  # First 100 chars