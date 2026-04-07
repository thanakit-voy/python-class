# Extra Exercise 22_01 - try / except
# Topic: try / except
# Scenario: Robust Calculator
# =============================
#
# Build a calculator that handles ALL possible errors gracefully —
# it should NEVER crash, no matter what the user types.
#
# Task:
#   Part A — Safe operations:
#     Write a function safe_calculate(a_str, operator, b_str) that:
#       1. Converts a_str and b_str to floats inside try/except ValueError.
#          On failure: return (None, "Invalid number: ...")
#       2. Performs the operation:
#            "+"  → add
#            "-"  → subtract
#            "*"  → multiply
#            "/"  → divide (catch ZeroDivisionError)
#            "%"  → modulo (catch ZeroDivisionError)
#            "**" → power
#       3. For unknown operator: return (None, "Unknown operator: X")
#       4. On success: return (result, None)  ← (value, error_message)
#     Test every case including division by zero and bad inputs.
#
#   Part B — Interactive calculator loop:
#     Keep asking for input until the user types "quit".
#     Input format: "10 + 5"  (two numbers with operator in between)
#     Parse using: parts = expression.split()
#     Handle: wrong number of parts, bad numbers, bad operator, /0.
#     Print result OR a helpful error message.
#     Never crash.
#
#   Part C — Exception chaining:
#     Write a function parse_expression(text) that:
#       - Splits the text into parts
#       - Raises ValueError with a clear message if format is wrong
#     Call it from the loop and catch its exceptions.
#
# Hint:
#   - Return a tuple (result, error) — caller checks if error is None.
#   - expression.split() splits "10 + 5" into ["10", "+", "5"].
#   - len(parts) != 3 means the format is wrong.
#   - Use except Exception as e: print(str(e)) to catch any unexpected error.

# Write your functions here:
