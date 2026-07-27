# Reading a file

# Method 1: Using 'with' statement (BEST - auto-closes file)
print("Method 1: Reading with 'with' statement")
with open("files/employees.txt") as f:
    for line in f:
        print(line.strip())  # .strip() removes newline character

print("\n---\n")

# Method 2: Read entire file at once
print("Method 2: Read entire file")
with open("files/employees.txt") as f:
    content = f.read()
    print(content)

print("\n---\n")

# Method 3: Read into a list of lines
print("Method 3: Read into list")
with open("files/employees.txt") as f:
    lines = f.readlines()
    print(f"Total lines: {len(lines)}")
    for line in lines:
        print(line.strip())