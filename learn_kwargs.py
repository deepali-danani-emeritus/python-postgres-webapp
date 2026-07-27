def create_employee(**details):
    for key, value in details.items():
        print(f"{key}: {value}")

def create_procurement(**config):
    return {
        "bucket_id": config.get("bucket_id"),
        "quantity": config.get("quantity"),
        "org_id": config.get("org_id"),
        "status": "draft"
    }

# Call with different keyword arguments
print("Employee 1:")
create_employee(name="Alice", role="Admin", department="IT")

print("\nEmployee 2:")
create_employee(name="Bob", role="User")

print("\n---\n")

# Create procurement
procurement = create_procurement(bucket_id="bucket-pro", quantity=1000, org_id="org-123")
print(f"Procurement: {procurement}")