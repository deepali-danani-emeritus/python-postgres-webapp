class BankAccount:
    def __init__(self, balance):
        self.balance = balance      # Public (no underscore)
        self._internal_id = 12345   # Protected (single underscore)
        self.__secret = "password"  # Private (double underscore)
    
    def get_balance(self):
        return self.balance

account = BankAccount(1000)

# Public - use freely
print(f"Balance: {account.balance}")

# Protected - works but discouraged
print(f"Internal ID: {account._internal_id}")

# Private - hidden (but not really)
try:
    print(f"Secret: {account.__secret}")
except AttributeError:
    print("Can't access __secret directly")

# But you CAN if you know the trick:
print(f"Secret (via name mangling): {account._BankAccount__secret}")