# Extra Exercise 14_01 - Logical Operators
# Topic: Logical Operators (and, or, not)
# Scenario: Theme Park Ride Eligibility
# ========================================
#
# A theme park checks multiple conditions before letting guests on rides.
#
# Task:
#   Evaluate each rule and print True/False with the guest's name and rule name.
#
#   Guest data is given below. Evaluate for EACH guest.
#
#   Ride Rules:
#     1. "Rocket Coaster"   — height >= 140 cm AND age >= 12 AND no_heart_condition
#     2. "Kids Carousel"    — age <= 10 OR height <= 120
#     3. "Haunted Mansion"  — age >= 13 AND NOT is_scared_of_dark
#     4. "Water Slide"      — height >= 120 AND (age >= 8 OR accompanied_by_adult)
#     5. "VIP Lounge"       — has_vip_pass AND (age >= 18 OR accompanied_by_adult)
#     6. "Any Ride"         — NOT is_banned
#
#   Expected output format:
#     --- Guest: Tom (age 15, 145cm) ---
#     Rocket Coaster  : True
#     Kids Carousel   : False
#     ...
#
# Part B — Logic puzzle:
#   A ride requires: (A and B) or (C and not D)
#   List ALL combinations of True/False for A, B, C, D that allow entry.
#   Hint: Use a for loop with range(2) — you'll need 4 nested loops.
#   (This is a preview of loops — give it a try!)
#
# Hint:
#   - 'and' = both must be True.
#   - 'or'  = at least one must be True.
#   - 'not' = flip True to False.

# Guest 1 — Tom
tom_age                  = 15
tom_height               = 145
tom_no_heart_condition   = True
tom_is_scared_of_dark    = False
tom_accompanied_by_adult = False
tom_has_vip_pass         = False
tom_is_banned            = False

# Guest 2 — Lily
lily_age                  = 8
lily_height               = 115
lily_no_heart_condition   = True
lily_is_scared_of_dark    = True
lily_accompanied_by_adult = True
lily_has_vip_pass         = False
lily_is_banned            = False

# Write your eligibility checks here:
