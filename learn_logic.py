age = 25
salary = 60000
is_active = True
is_blocked = False

# Using 'and'
print(f"Age > 18 and Salary > 50000: {age > 18 and salary > 50000}")

# Using 'or'
print(f"Is active or Is blocked: {is_active or is_blocked}")

# Using 'not'
print(f"Not blocked: {not is_blocked}")

# Complex condition
if age > 18 and salary > 50000 and is_active:
    print("✅ User is eligible for premium account")
else:
    print("❌ User is not eligible")