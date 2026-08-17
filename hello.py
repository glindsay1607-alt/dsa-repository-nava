class BankAccount:
    """A simple bank account."""

    def __init__(self, owner, balance=0):
        # Step 1: Set the owner and starting balance
        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self._owner = owner
        self._balance = balance

    def get_balance(self):
        # Step 2: Get the current balance
        return self._balance

    def deposit(self, amount):
        # Step 3: Add money to the account
        if amount <= 0:
            raise ValueError("Deposit must be positive")

        self._balance += amount

    def withdraw(self, amount):
        # Step 4: Take money from the account
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")

        if amount > self._balance:
            raise ValueError("Not enough money")

        self._balance -= amount

    def __str__(self):
        # Step 5: Display the account information
        return f"{self._owner}: {self._balance:.2f}"


if _name_ == "_main_":
    print("BankAccount program")
