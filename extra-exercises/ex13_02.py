# Extra Exercise 13_02 - More Math Operators
# Topic: Augmented Assignment
# Scenario: Simple Bank Account Ledger
# =======================================
#
# Simulate a bank account over one month of transactions.
# Print a running balance after every transaction.
# Use only augmented assignment operators for balance changes.
#
# Task:
#   Starting balance: 3000.00
#
#   Transactions (apply in order):
#     Date  Description              Amount
#     Apr 1  Salary deposit          +5500.00
#     Apr 3  Rent payment            -1200.00
#     Apr 5  Grocery shopping        -320.50
#     Apr 8  Streaming subscriptions -45.00
#     Apr 10 Freelance payment       +800.00
#     Apr 15 Electricity bill        -95.75
#     Apr 20 Dining out              -180.00
#     Apr 25 Interest (0.5% monthly) +balance * 0.005  (on current balance)
#     Apr 28 ATM withdrawal          -500.00
#
#   After each transaction, print a line like:
#     Apr 1  | Salary deposit         | +$5500.00 | Balance: $8500.00
#
#   At the end, print:
#     - Total deposited
#     - Total withdrawn
#     - Net change
#     - Final balance
#
# Hint:
#   - Keep separate running totals for deposits and withdrawals.
#   - total_deposits += amount (only when amount is positive)
#   - For the interest, calculate the interest amount first, then += it.
#   - Use f-strings to format dollar amounts to 2 decimal places.

balance = 3000.00

# Write your ledger simulation here:
