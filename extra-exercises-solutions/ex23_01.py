# Solution - Extra Exercise 23_01 - Class / BankAccount

class BankAccount:
    def __init__(self, owner_name, account_number, balance=0.0):
        self.owner_name     = owner_name
        self.account_number = account_number
        self.balance        = balance
        self.transactions   = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.balance += amount
        self.transactions.append({"type": "deposit", "amount": amount})

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount
        self.transactions.append({"type": "withdrawal", "amount": amount})

    def get_balance(self):
        return self.balance

    def get_statement(self):
        print(f"Account: {self.account_number} ({self.owner_name})")
        print("─" * 38)
        for t in self.transactions:
            if t["type"] == "deposit":
                print(f"  {'Deposit':<12} + ${t['amount']:>8.2f}")
            else:
                print(f"  {'Withdrawal':<12} - ${t['amount']:>8.2f}")
        print("─" * 38)
        print(f"  {'Balance':<12}   ${self.balance:>8.2f}")

    def transfer(self, amount, other_account):
        self.withdraw(amount)
        other_account.deposit(amount)

    def __str__(self):
        return (f"BankAccount[{self.account_number}] {self.owner_name} "
                f"| Balance: ${self.balance:.2f}")


# --- Tests ---
acc1 = BankAccount("James Wilson",  "ACC-00123")
acc2 = BankAccount("Sara Lee",      "ACC-00456", 500.00)

acc1.deposit(1000)
acc1.deposit(500)
acc1.withdraw(200)
acc2.deposit(300)
acc1.transfer(250, acc2)

print(acc1)
print(acc2)
print()
acc1.get_statement()
print()
acc2.get_statement()

# ValueError tests
print()
try:
    acc1.withdraw(99999)
except ValueError as e:
    print("Error:", e)

try:
    acc1.deposit(-50)
except ValueError as e:
    print("Error:", e)
