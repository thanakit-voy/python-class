# Extra Exercise 21_02 - Function
# Topic: Function
# Scenario: Password Strength Checker
# ======================================
#
# Security tools use multiple rules to evaluate password strength.
# Build a set of functions that can be composed together.
#
# Task:
#   Write each function below. All return values (not just print).
#
#   1. has_uppercase(password)
#      Returns True if password contains at least one uppercase letter.
#      Hint: any(c.isupper() for c in password)
#
#   2. has_lowercase(password)
#      Returns True if password has at least one lowercase letter.
#
#   3. has_digit(password)
#      Returns True if password contains at least one digit.
#      Hint: any(c.isdigit() for c in password)
#
#   4. has_special(password)
#      Returns True if password contains at least one character from:
#      "!@#$%^&*()-_=+[]{}|;:',.<>?/"
#
#   5. is_long_enough(password, min_length=8)
#      Returns True if len(password) >= min_length.
#
#   6. get_strength(password)
#      Returns a score 0–5 based on how many rules pass (one point each).
#      Uses all 5 functions above.
#
#   7. get_strength_label(password)
#      Returns "Very Weak" / "Weak" / "Fair" / "Strong" / "Very Strong"
#      based on the score from get_strength().
#      0 → "Very Weak", 1-2 → "Weak", 3 → "Fair", 4 → "Strong", 5 → "Very Strong"
#
#   8. check_password(password)
#      Prints a full report:
#        Password  : ********  (mask with * × len)
#        Length    : 12
#        Uppercase : ✓ / ✗
#        Lowercase : ✓ / ✗
#        Digit     : ✓ / ✗
#        Special   : ✓ / ✗
#        Strength  : Strong (4/5)
#
#   Test with: "hello", "Hello1", "Hello1!", "C0mpl3x!Pass"
#
# Hint:
#   - any(condition for c in string) returns True if ANY character matches.
#   - "✓" if condition else "✗"  is a one-line if expression.
#   - "*" * len(password) creates the masked version.

# Write your functions here:


# Tests:
