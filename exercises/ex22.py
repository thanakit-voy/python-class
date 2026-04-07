# Exercise 22 - try / except
# ============================
# Topic: try / except
#
# Real programs must handle unexpected input gracefully.
# The school's data entry system needs to catch errors without crashing.
#
# Task:
#   Part A - Basic Error Handling
#     Wrap each operation in a try/except block and print a friendly message
#     if it fails:
#
#     1. Convert a user-entered string to an integer.
#        Catch: ValueError
#        Message: "Please enter a valid whole number."
#
#     2. Access an index in a list.
#        Catch: IndexError
#        Message: "That student index does not exist."
#
#     3. Divide a score by a number of exams.
#        Catch: ZeroDivisionError
#        Message: "Cannot divide by zero — number of exams must be > 0."
#
#     4. Look up a key in a dictionary.
#        Catch: KeyError
#        Message: "That subject is not in the gradebook."
#
#   Part B - try / except / else / finally
#     5. Write a block that:
#        - Tries to convert an input to float and calculate a GPA
#        - else: prints "GPA recorded successfully: X"  (runs only if no error)
#        - finally: prints "Attempt complete."  (always runs)
#
#   Part C - Raising Exceptions
#     6. Write a function set_gpa(value) that raises a ValueError with the
#        message "GPA must be between 0.0 and 4.0" if value is out of range.
#        Test it by calling set_gpa(5.0) inside a try/except.
#
# Hint:
#   - try: contains the risky code.
#   - except ErrorType: handles that specific error.
#   - else: runs only if NO exception occurred.
#   - finally: ALWAYS runs (cleanup code goes here).
#   - raise ValueError("message") triggers an exception on purpose.

students = ["Alice", "Bob", "Carlos"]
gradebook = {"Math": 90, "English": 85}
num_exams = 0

# Write your solutions here:

