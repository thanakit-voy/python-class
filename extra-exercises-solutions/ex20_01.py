# Solution - Extra Exercise 20_01 - while Loop / Number Guessing Game

secret_number = 42

# --- Part B: Choose difficulty ---
print("Choose difficulty:")
print("  1. Easy   (10 attempts, 1-50)")
print("  2. Medium (7 attempts,  1-100)")
print("  3. Hard   (5 attempts,  1-200)")

choice = input("Your choice: ").strip()

if choice == "1":
    max_attempts = 10
    low, high    = 1, 50
elif choice == "3":
    max_attempts = 5
    low, high    = 1, 200
else:
    max_attempts = 7
    low, high    = 1, 100

# --- Part C: Play-again outer loop ---
while True:
    attempts = 0
    won      = False
    print(f"\nGuess a number between {low} and {high}. You have {max_attempts} attempts.")

    # --- Part A: Main guess loop ---
    while attempts < max_attempts:
        guess_str = input(f"Attempt {attempts + 1}/{max_attempts}: ")
        if not guess_str.isdigit():
            print("Please enter a whole number.")
            continue

        guess    = int(guess_str)
        attempts += 1

        if guess == secret_number:
            print(f"Correct! You got it in {attempts} attempt(s)!")
            won = True
            break
        elif guess < secret_number:
            print("Higher!")
        else:
            print("Lower!")

    if not won:
        print(f"Game over! The number was {secret_number}.")

    again = input("\nPlay again? (yes/no): ").strip().lower()
    if again != "yes":
        print("Thanks for playing!")
        break
