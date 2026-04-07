# Extra Exercise 13_01 - More Math Operators
# Topic: Augmented Assignment (+=, -=, *=, /=, //=, %=, **=)
# Scenario: Shopping Cart Live Tracker
# ==========================================
#
# An e-commerce cart updates the running total as items are added/removed.
# Use ONLY augmented assignment operators (no x = x + y style).
#
# Task:
#   Start: cart_total = 0.0, item_count = 0, loyalty_points = 200
#
#   Simulate these events in order:
#     1. Add a $29.99 jacket       → += to cart_total, += 1 to item_count
#     2. Add a $15.50 book         → same
#     3. Add a $8.75 mug × 3      → add 3 × price, += 3 to item_count
#     4. Remove the book           → -= from cart_total, -= 1 from item_count
#     5. Apply 10% discount        → *= 0.90
#     6. Apply $5 coupon           → -= 5
#     7. Add 7% tax                → *= 1.07
#     8. Earn loyalty points: 1 point per dollar spent (floor)
#        → loyalty_points += int(cart_total)
#     9. Redeem 50 loyalty points (worth $0.50 each)
#        → cart_total -= 50 * 0.50
#        → loyalty_points -= 50
#
#   Print the cart total and item count after EACH step.
#   Print the final loyalty points balance.
#
# Hint:
#   - x *= 0.90 means "reduce x by 10%".
#   - int() truncates (floors) a float to an integer.
#   - Each step should be one line using an augmented operator.

cart_total     = 0.0
item_count     = 0
loyalty_points = 200

# Write your steps here:
