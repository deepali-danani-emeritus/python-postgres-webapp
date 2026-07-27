# Example 1: INSERT (shifts)
employees1 = ["Alice", "Bob", "Charlie"]
print("Before insert:", employees1)
employees1.insert(1, "Eve")
print("After insert at index 1:", employees1)
print(f"List length: {len(employees1)}")

print("\n---\n")

# Example 2: REPLACE (overwrites)
employees2 = ["Alice", "Bob", "Charlie"]
print("Before replace:", employees2)
employees2[1] = "Eve"
print("After replace at index 1:", employees2)
print(f"List length: {len(employees2)}")