# List Comprehension 1: Simple transformation
numbers = [1, 2, 3, 4, 5]
doubled = [x * 2 for x in numbers]
print(f"Doubled: {doubled}")

print("\n---\n")

# List Comprehension 2: With condition (filter)
numbers = range(1, 11)
evens = [x for x in numbers if x % 2 == 0]
print(f"Even numbers: {evens}")

print("\n---\n")

# List Comprehension 3: Complex transformation
names = ["alice", "bob", "charlie"]
capitalized = [name.upper() for name in names]
print(f"Capitalized: {capitalized}")

print("\n---\n")

# Dictionary Comprehension 1: Simple mapping
names = ["Alice", "Bob", "Charlie"]
name_lengths = {name: len(name) for name in names}
print(f"Name lengths: {name_lengths}")

print("\n---\n")

# Dictionary Comprehension 2: With condition
numbers = range(1, 11)
squared_if_even = {x: x**2 for x in numbers if x % 2 == 0}
print(f"Squared evens: {squared_if_even}")

print("\n---\n")

# Dictionary Comprehension 3: Transform keys and values
departments = ["IT", "HR", "Finance"]
dept_count = {dept: len(dept) for dept in departments}
print(f"Department lengths: {dept_count}")

print("\n---\n")

# Set Comprehension
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique_squares = {x**2 for x in numbers}
print(f"Unique squares: {unique_squares}")