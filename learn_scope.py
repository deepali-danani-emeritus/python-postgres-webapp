x = 100  # GLOBAL scope

def my_function():
    y = 50  # LOCAL scope (only exists in this function)
    print(f"Inside function: x = {x}, y = {y}")
    return y

print(f"Outside function: x = {x}")
my_function()
print(f"Can I access y? ", end="")
try:
    print(y)
except NameError:
    print("NO - y does not exist outside function")