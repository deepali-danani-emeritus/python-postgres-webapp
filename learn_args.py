def print_names(*names):
    for name in names:
        print(f"Name: {name}")

def multiply(*numbers):
    result = 1
    for num in numbers:
        result *= num
    return result

# Call with different number of arguments
print_names("Alice", "Bob", "Charlie")

print("\n---\n")

print(f"2 * 3 = {multiply(2, 3)}")
print(f"2 * 3 * 4 = {multiply(2, 3, 4)}")
print(f"2 * 3 * 4 * 5 = {multiply(2, 3, 4, 5)}")