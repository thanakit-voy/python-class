# Solution - Extra Exercise 20_02 - while Loop / ATM Simulator

correct_pin    = "1234"
balance        = 1000.00
transactions   = []

# --- Part A: PIN verification ---
attempts = 0
authenticated = False

while attempts < 3:
    pin = input("Enter PIN: ")
    attempts += 1
    if pin == correct_pin:
        authenticated = True
        print("PIN accepted.\n")
        break
    else:
        remaining = 3 - attempts
        if remaining > 0:
            print(f"Wrong PIN. {remaining} attempt(s) left.")

if not authenticated:
    print("Card blocked. Please contact your bank.")
else:
    # --- Part B: ATM Menu ---
    while True:
        print("\n====== ATM MENU ======")
        print("1. Check balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transaction history")
        print("5. Exit")
        option = input("Choose an option: ").strip()

        if option == "1":
            print(f"Current balance: ${balance:.2f}")

        elif option == "2":
            amt_str = input("Enter deposit amount: $")
            try:
                amount = float(amt_str)
                if amount <= 0:
                    print("Amount must be greater than zero.")
                else:
                    balance += amount
                    transactions.append(f"Deposit:    +${amount:.2f}")
                    print(f"Deposited ${amount:.2f}. New balance: ${balance:.2f}")
            except ValueError:
                print("Invalid amount.")

        elif option == "3":
            amt_str = input("Enter withdrawal amount: $")
            try:
                amount = float(amt_str)
                if amount <= 0:
                    print("Amount must be greater than zero.")
                elif amount > balance:
                    print("Insufficient funds.")
                else:
                    balance -= amount
                    transactions.append(f"Withdrawal: -${amount:.2f}")
                    print(f"Dispensing ${amount:.2f}. New balance: ${balance:.2f}")
            except ValueError:
                print("Invalid amount.")

        elif option == "4":
            if not transactions:
                print("No transactions yet.")
            else:
                print("--- Transaction History ---")
                for t in transactions:
                    print(" ", t)
                print(f"  Balance: ${balance:.2f}")

        elif option == "5":
            print("Thank you for using our ATM. Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1-5.")
