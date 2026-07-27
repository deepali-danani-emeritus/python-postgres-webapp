numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(f"Original: {numbers}")
print(f"numbers[2:5]: {numbers[2:5]}")
print(f"numbers[:3]: {numbers[:3]}")
print(f"numbers[5:]: {numbers[5:]}")
print(f"numbers[::2]: {numbers[::2]}")
print(f"numbers[::-1]: {numbers[::-1]}")

print("\n---\n")

# Practical example: Get first half and second half
employees = ["Alice", "Bob", "Charlie", "David", "Eve"]
mid = len(employees) // 2

first_half = employees[:mid]
second_half = employees[mid:]

print(f"First half: {first_half}")
print(f"Second half: {second_half}")