# Exercise 20 - while Loop
# ==========================
# Topic: while Loop
#
# A while loop repeats as long as a condition is True.
# It's perfect for menus, retrying input, and unknown iteration counts.
#
# Task:
#   Part A - Input Validation
#     Ask the user to enter a score between 0 and 100.
#     Keep asking UNTIL they enter a valid number.
#     Print "Valid score entered: X" when they finally do.
#
#   Part B - Simple Menu System
#     Build a console menu that keeps running until the user chooses to quit:
#
#       ===== School Menu =====
#       1. View student list
#       2. Add a student
#       3. Check GPA
#       4. Exit
#       Choose an option:
#
#     - Option 1: print a fixed student list
#     - Option 2: ask for a name and append it to the list
#     - Option 3: ask for a GPA and print the letter grade (A/B/C/D/F)
#     - Option 4: print "Goodbye!" and exit the loop
#     - Any other input: print "Invalid option, try again."
#
#   Part C - Countdown
#     Use a while loop to count down from 10 to 1, then print "Blast off!".
#
# Hint:
#   - while True: creates an infinite loop. Use 'break' to exit it.
#   - Use int(input(...)) carefully — it raises an error on non-numeric input.
#     For now you can assume the user enters a number, or wrap in try/except (ex21.py).
#   - A flag variable like 'running = True' is another way to control a while loop.

# Write your solutions here:

