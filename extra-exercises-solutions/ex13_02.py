# Solution - Extra Exercise 13_02 - Augmented Assignment / Bank Ledger

balance           = 3000.00
total_deposits    = 0.0
total_withdrawals = 0.0

transactions = [
    ("Apr 1",  "Salary deposit",          5500.00),
    ("Apr 3",  "Rent payment",           -1200.00),
    ("Apr 5",  "Grocery shopping",        -320.50),
    ("Apr 8",  "Streaming subscriptions",  -45.00),
    ("Apr 10", "Freelance payment",        800.00),
    ("Apr 15", "Electricity bill",         -95.75),
    ("Apr 20", "Dining out",              -180.00),
    ("Apr 28", "ATM withdrawal",          -500.00),
]

print(f"{'Date':<7} | {'Description':<25} | {'Amount':>10} | Balance")
print("-" * 65)

for date, description, amount in transactions:
    # Special case: interest is calculated on current balance
    if description == "Interest (0.5% monthly)":
        amount = balance * 0.005

    balance += amount

    if amount > 0:
        total_deposits += amount
        sign = "+"
    else:
        total_withdrawals += abs(amount)
        sign = ""

    print(f"{date:<7} | {description:<25} | {sign}${amount:>8.2f} | ${balance:.2f}")

# Apply interest separately (after loop position shown above)
interest = balance * 0.005
balance += interest
total_deposits += interest
print(f"{'Apr 25':<7} | {'Interest (0.5% monthly)':<25} | +${interest:>8.2f} | ${balance:.2f}")

print("-" * 65)
print(f"Total deposited   : ${total_deposits:.2f}")
print(f"Total withdrawn   : ${total_withdrawals:.2f}")
print(f"Net change        : ${total_deposits - total_withdrawals:.2f}")
print(f"Final balance     : ${balance:.2f}")
