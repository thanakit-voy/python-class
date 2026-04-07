# Extra Exercise 19_01 - for Loop
# Topic: for Loop
# Scenario: FizzBuzz & Number Patterns
# =======================================
#
# FizzBuzz is a classic programming challenge used in interviews.
# It tests your ability to combine loops and conditions.
#
# Task:
#   Part A — Classic FizzBuzz:
#     Print numbers 1 to 50.
#     But: if divisible by 3 → print "Fizz" instead
#          if divisible by 5 → print "Buzz" instead
#          if divisible by both 3 and 5 → print "FizzBuzz" instead
#     Hint: check divisible-by-both FIRST in your if/elif chain.
#     Hint: use the % operator to check divisibility (n % 3 == 0).
#
#   Part B — Multiplication table:
#     Print the multiplication table for numbers 1 to 5:
#       1 x 1 = 1    1 x 2 = 2   ...   1 x 10 = 10
#       2 x 1 = 2    2 x 2 = 4   ...   2 x 10 = 20
#       ...
#     Hint: use a nested for loop.
#     Hint: use end="\t" or end="  " to keep results on one line.
#
#   Part C — Number pyramid:
#     Print this pattern using loops (n=5 rows):
#       *
#       * *
#       * * *
#       * * * *
#       * * * * *
#     Hint: for i in range(1, n+1): print("* " * i)
#
#   Part D — Sum of squares:
#     Calculate 1² + 2² + 3² + ... + 20²
#     Use a for loop and a running total.
#     Expected: 2870
#
# Hint:
#   - range(1, 51) generates numbers 1 through 50.
#   - n % 3 == 0 checks if n is divisible by 3.
#   - Nested for loops: put one for loop inside another.
