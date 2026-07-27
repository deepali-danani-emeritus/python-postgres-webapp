# Create a set
tags = {"python", "database", "backend", "python"}  # Duplicate ignored

print(f"Tags: {tags}")
print(f"Number of tags: {len(tags)}")

print("\n---\n")

# Add items
tags.add("frontend")
print(f"After adding frontend: {tags}")

# Remove items
tags.remove("backend")
print(f"After removing backend: {tags}")

print("\n---\n")

# Check if item exists
if "python" in tags:
    print("Python is in tags")

print("\n---\n")

# Set operations (union, intersection, difference)
set1 = {"apple", "banana", "cherry"}
set2 = {"banana", "cherry", "date"}

print(f"Set 1: {set1}")
print(f"Set 2: {set2}")

print(f"Union (all items): {set1.union(set2)}")
print(f"Intersection (common): {set1.intersection(set2)}")
print(f"Difference (in set1 but not set2): {set1.difference(set2)}")

print("\n---\n")

# Remove duplicates from list
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique_numbers = list(set(numbers))
print(f"Original list: {numbers}")
print(f"Unique numbers: {sorted(unique_numbers)}")