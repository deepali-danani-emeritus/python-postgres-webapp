def multiply(a, b):
    result = a * b
    print(f"Inside function: result = {result}")
    return result

print("Before calling function")
x = multiply(4, 5)
print(f"After calling function: x = {x}")
print(f"Can I access 'result'? {result if 'result' in dir() else 'NO - result does not exist'}")