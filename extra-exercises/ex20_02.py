# Extra Exercise 20_02 - while Loop
# Topic: while Loop
# Scenario: ATM Machine Simulator
# ==================================
#
# Simulate an ATM with PIN verification, balance checking, and transactions.
#
# Task:
#   Part A — PIN verification (max 3 attempts):
#     The correct PIN is 1234 (hardcoded).
#     Give the user 3 attempts. After 3 wrong tries: print "Card blocked." and exit.
#     After correct PIN: proceed to the main menu.
#
#   Part B — ATM Main Menu (keep running until "Exit"):
#     Show this menu each time:
#       ====== ATM MENU ======
#       1. Check balance
#       2. Deposit
#       3. Withdraw
#       4. Transaction history
#       5. Exit
#
#     1. Check balance: print current balance.
#     2. Deposit: ask amount, add to balance, print new balance.
#        Validate: amount must be > 0.
#     3. Withdraw: ask amount, subtract from balance if sufficient.
#        Validate: amount must be > 0 AND <= balance.
#        Print "Insufficient funds." if not enough.
#     4. Transaction history: print a list of all deposits and withdrawals.
#     5. Exit: print "Thank you for using our ATM. Goodbye!" and stop.
#
#   Part C — Transaction log:
#     Keep a list of transaction strings like:
#       ["Deposit: +$500.00", "Withdrawal: -$200.00", ...]
#     Print it in option 4.
#
# Hint:
#   - Use a while loop with a attempts counter for the PIN.
#   - Use while True: with break for the main menu.
#   - Keep track of balance as a variable and update it with += / -=.
#   - Append each transaction description to a list.

correct_pin = "1234"
balance     = 1000.00

# Write your ATM simulation here:
