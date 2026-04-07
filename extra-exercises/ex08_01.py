# Extra Exercise 08_01 - Math Operators
# Topic: Math Operators
# Scenario: Restaurant Bill Calculator
# =======================================
#
# You are building a bill-splitting feature for a restaurant app.
#
# Task:
#   Using the given values, calculate and print:
#
#   1. Subtotal (sum of all item prices × quantities)
#   2. Tax amount  (subtotal × tax_rate)
#   3. Total before tip (subtotal + tax)
#   4. Tip amount  (total_before_tip × tip_rate)
#   5. Grand total (total_before_tip + tip)
#   6. Split amount per person (grand_total / num_people)
#      Round to 2 decimal places.
#   7. Each person's share rounded UP to the nearest dollar.
#      (Hint: use math.ceil() — import math first)
#   8. If everyone pays the rounded-up amount, how much extra is collected?
#      (rounded_up × num_people) - grand_total
#
#   Print a clean bill summary with all values.
#
# Bonus:
#   9. What percentage of the grand total is the tip? (tip / grand_total * 100)
#
# Hint:
#   - import math  gives you math.ceil() for rounding up.
#   - // rounds DOWN, math.ceil() rounds UP.
#   - round(x, 2) rounds to 2 decimal places.

burger_price = 12.50
burger_qty   = 3
pasta_price  = 14.00
pasta_qty    = 2
drinks_price = 4.50
drinks_qty   = 5

tax_rate     = 0.07    # 7%
tip_rate     = 0.15    # 15%
num_people   = 5

# Write your calculations here:
