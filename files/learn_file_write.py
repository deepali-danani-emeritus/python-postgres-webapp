print("\n---\n")

# Writing to a file (overwrite)
print("Writing to file:")
with open("files/output.txt", "w") as f:
    f.write("Line 1: Hello\n")
    f.write("Line 2: World\n")
    f.write("Line 3: Python\n")

print("File written!")

# Verify by reading it back
with open("files/output.txt") as f:
    print("\nContent of output.txt:")
    print(f.read())

print("\n---\n")

# Appending to a file (add to end)
print("Appending to file:")
with open("files/output.txt", "a") as f:
    f.write("Line 4: Appended\n")

with open("files/output.txt") as f:
    print("Content after append:")
    print(f.read())