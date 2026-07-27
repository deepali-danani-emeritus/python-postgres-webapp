# Create tuples
coordinates = (10, 20)
person = ("Alice", 30, "New York")

# Access items (same as list)
print(f"X: {coordinates[0]}")
print(f"Y: {coordinates[1]}")
print(f"Name: {person[0]}")

# Tuple unpacking
x, y = coordinates
print(f"\nUnpacked: x={x}, y={y}")

name, age, city = person
print(f"Person: {name}, {age} years old, lives in {city}")

print("\n---\n")

# Try to modify tuple (will fail)
try:
    coordinates[0] = 30  # ❌ Will error
except TypeError as e:
    print(f"Error (expected): {e}")

print("\n---\n")

# Tuple as dictionary key (lists can't do this)
location_data = {
    (10, 20): "Point A",
    (30, 40): "Point B",
    (50, 60): "Point C"
}

print(f"Location at (10, 20): {location_data[(10, 20)]}")

print("\n---\n")

# Loop through tuple
print("Loop through tuple:")
for item in person:
    print(f"  - {item}")