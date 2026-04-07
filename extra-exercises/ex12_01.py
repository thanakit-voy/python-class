# Extra Exercise 12_01 - Making Decisions
# Topic: if / elif / else
# Scenario: Movie Ticket Pricing System
# ========================================
#
# A cinema uses multiple rules to determine the ticket price.
#
# Task:
#   Part A — Age-based pricing:
#     Under 5    → Free
#     5–12       → $6.00 (Child)
#     13–17      → $9.50 (Teen)
#     18–64      → $14.00 (Adult)
#     65+        → $8.00 (Senior)
#     Print the price and the category label.
#
#   Part B — Day & time discount:
#     If it is a weekday (Monday–Friday) AND before 17:00 → 20% off
#     If it is Saturday or Sunday → no discount
#     Apply the discount to the price from Part A.
#
#   Part C — Membership discount:
#     If the customer has a membership AND the total (after B) > $10 → extra $2 off
#     Print the final price.
#
#   Part D — Combine everything into a printed ticket summary:
#     Category  : Adult
#     Base price: $14.00
#     Discount  : $2.80 (weekday matinee)
#     Membership: -$2.00
#     Final     : $9.20
#
# Hint:
#   - Use elif chains for Part A.
#   - The 'and' keyword combines two conditions in one if statement.
#   - For the day check, compare day to the string "Saturday" or "Sunday".

customer_age  = 35
day           = "Wednesday"    # e.g. "Monday", "Saturday"
hour          = 14             # 24-hour format
has_membership = True

# Write your logic here:
