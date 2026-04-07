# Extra Exercise 23_01 - Class
# Topic: Class
# Scenario: Bank Account
# ========================
#
# Model a bank account as a class with proper encapsulation.
#
# Task:
#   Create a class BankAccount with:
#
#   Attributes (set in __init__):
#     - owner_name    (str)
#     - account_number (str, e.g. "ACC-00123")
#     - balance       (float, default 0.0)
#     - transactions  (list, starts empty)
#
#   Methods:
#     - deposit(amount)
#         Add amount to balance.
#         Raise ValueError if amount <= 0.
#         Append to transactions: {"type": "deposit", "amount": amount}
#
#     - withdraw(amount)
#         Subtract amount from balance.
#         Raise ValueError if amount <= 0.
#         Raise ValueError if amount > balance ("Insufficient funds").
#         Append to transactions: {"type": "withdrawal", "amount": amount}
#
#     - get_balance()
#         Return the current balance.
#
#     - get_statement()
#         Print a formatted statement:
#           Account: ACC-00123 (James Wilson)
#           ──────────────────────────────
#           Deposit     + $500.00
#           Withdrawal  - $200.00
#           Deposit     + $1000.00
#           ──────────────────────────────
#           Balance     : $1300.00
#
#     - transfer(amount, other_account)
#         Withdraw from self, deposit into other_account.
#         Raise ValueError if amount > self.balance.
#
#     - __str__()
#         Return: "BankAccount[ACC-00123] James Wilson | Balance: $1300.00"
#
#   Test:
#     1. Create two accounts.
#     2. Deposit into each.
#     3. Withdraw from one.
#     4. Transfer between them.
#     5. Print statements for both.
#     6. Test ValueError cases (withdraw too much, deposit negative).
#
# Hint:
#   - Use self.transactions.append({...}) to record each transaction.
#   - Format money: f"${amount:.2f}"
#   - Transfer = withdraw from self + deposit into target.

# Write your BankAccount class here:


# Tests:
