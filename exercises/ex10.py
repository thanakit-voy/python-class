# Exercise 10 - f-strings
# ========================
# Topic: f-strings (Formatted String Literals)
#
# The school wants to generate clean, formatted report cards using f-strings.
#
# Task:
#   Rewrite the print statements below using f-strings instead of concatenation.
#   Then extend the report with the extra formatting tasks.
#
#   Part A - Convert these concatenation prints to f-strings:
#     1. "Student: " + first_name + " " + last_name
#     2. "ID: STU-" + str(student_id)
#     3. "Average Score: " + str(round(average, 2))
#
#   Part B - Use f-string formatting specifiers:
#     4. Print average with exactly 2 decimal places using :.2f
#     5. Print student_id padded to 6 digits with leading zeros using :06d
#     6. Print a percentage: attendance formatted as a % with 1 decimal place
#        e.g., 0.947 -> "94.7%"  (hint: use :.1% format specifier)
#     7. Print a right-aligned name in a field of 20 characters using :>20
#
# Hint:
#   - f-strings start with f before the opening quote: f"Hello {name}"
#   - Format specifiers go after a colon inside the braces: f"{value:.2f}"
#   - :.2f means float with 2 decimal places.
#   - :06d means integer padded with zeros to width 6.
#   - :.1% multiplies by 100 and appends a % sign.

first_name = "Liam"
last_name = "Chen"
student_id = 342
average = 91.3678
attendance = 0.947

# --- Part A ---

# --- Part B ---

