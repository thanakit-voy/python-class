# Extra Exercise 22_02 - try / except
# Topic: try / except
# Scenario: CSV Data Parser & Validator
# ========================================
#
# Real data is messy. Build a parser that reads rows of text data,
# validates each field, and reports errors without crashing.
#
# Task:
#   Each row in `raw_data` is a comma-separated string:
#     "name, age, salary, is_active"
#
#   Write a function parse_employee(row_string) that:
#     1. Splits the string by comma.
#     2. Strips whitespace from each field.
#     3. Converts:
#          - age    → int    (raise ValueError if not a whole number)
#          - salary → float  (raise ValueError if not a number)
#          - is_active → bool  ("true"/"false" case-insensitive,
#                              raise ValueError if anything else)
#     4. Validates:
#          - age must be 18–70 (raise ValueError if out of range)
#          - salary must be > 0
#     5. Returns a dict: {"name": ..., "age": ..., "salary": ..., "is_active": ...}
#     6. Raises ValueError with a descriptive message for any problem.
#
#   Main processing:
#     Loop through raw_data.
#     For each row, try to parse it.
#       On success: add to `valid_employees` list.
#       On ValueError: add to `errors` list with the row and error message.
#     After processing all rows:
#       - Print all valid employees.
#       - Print all rows that had errors with their error messages.
#       - Print summary: "X valid, Y errors"
#
# Hint:
#   - row.split(",") splits by comma.
#   - field.strip() removes leading/trailing whitespace.
#   - "true".lower() == "true" converts to bool.
#   - raise ValueError(f"Age {age} is out of range") gives a clear message.

raw_data = [
    "Alice, 30, 55000.00, true",
    "Bob, 17, 42000.00, false",       # age too young
    "Carol, 45, -100.00, true",       # negative salary
    "Dave, twenty, 60000.00, true",   # age not a number
    "Eve, 28, 72000.00, yes",         # is_active not true/false
    "Frank, 55, 48000.50, false",
    "Grace, 33, 91000.00, TRUE",      # should work (case-insensitive)
    "Hank, 71, 30000.00, true",       # age too old
    "Iris",                           # missing fields
]

# Write your parser here:
