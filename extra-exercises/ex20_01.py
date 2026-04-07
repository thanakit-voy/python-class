# Extra Exercise 20_01 - while Loop
# Topic: while Loop
# Scenario: Number Guessing Game
# =================================
#
# Build a classic number guessing game with a limited number of attempts.
#
# Task:
#   The program picks a "secret" number (just hardcode it — no random needed).
#   The player has 7 attempts to guess it.
#
#   Rules:
#     - Each guess: tell the player if the answer is Higher or Lower.
#     - Count the attempts.
#     - If correct: print "Correct! You got it in X attempt(s)!"
#     - If out of attempts: print "Game over! The number was 42."
#
#   Part B — Difficulty levels:
#     Ask the player to choose a difficulty before the game:
#       1. Easy   → 10 attempts, number range 1–50
#       2. Medium → 7 attempts,  number range 1–100
#       3. Hard   → 5 attempts,  number range 1–200
#     Use if/elif to set max_attempts and hint the range.
#
#   Part C — Play again:
#     After the game ends, ask "Play again? (yes/no)".
#     If yes, restart the game loop.
#     If no, print "Thanks for playing!" and exit.
#
# Hint:
#   - Use a while loop with a counter: attempts = 0; while attempts < max_attempts:
#   - Use 'break' to exit the loop early when the player wins.
#   - For Part C, wrap everything in an outer while True loop.
#   - To compare input case-insensitively: answer.lower() == "yes"

secret_number = 42   # change this to test different numbers

# Write your game here:
