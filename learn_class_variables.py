class BankAccount:
    interest_rate = 0.05  # Class variable (shared by all instances)
    
    def __init__(self, name, balance):
        self.name = name           # Instance variable
        self.balance = balance     # Instance variable
    
    def show_info(self):
        print(f"{self.name}: ${self.balance}")
        print(f"Interest rate: {self.interest_rate}")

# Create objects
account1 = BankAccount("Alice", 1000)
account2 = BankAccount("Bob", 2000)

# Access class variable through class
print(f"Class interest rate: {BankAccount.interest_rate}")

# Access through object
account1.show_info()
account2.show_info()

# Change class variable
BankAccount.interest_rate = 0.10
print(f"New interest rate: {account1.interest_rate}")