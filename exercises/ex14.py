# Exercise 14 - Logical Operators (and, or, not)
# ================================================
# Topic: Logical Operators
#
# The school's system needs to make complex decisions based on multiple conditions.
#
# Task:
#   Evaluate each logical expression and print the result.
#   Add a comment explaining what rule each expression represents.
#
#   1. Can the student join the honor roll?
#      (gpa >= 3.5 AND attendance >= 0.90)
#
#   2. Is the student exempt from the final exam?
#      (score >= 85 AND attendance >= 0.95)
#
#   3. Does the student need academic support?
#      (gpa < 2.5 OR score < 60)
#
#   4. Is the student NOT on probation?
#      (use 'not' with is_on_probation)
#
#   5. Can the student register for an advanced course?
#      (gpa >= 3.0 AND NOT is_on_probation AND grade_level >= 10)
#
#   6. Should the teacher send a warning letter?
#      (attendance < 0.75 OR score < 55) AND NOT already_warned
#
#   Part B - Truth Table Challenge:
#     Fill in the comments to show the output for all combinations of
#     two boolean variables A and B for: A and B, A or B, not A.
#
# Hint:
#   - 'and' requires BOTH sides to be True.
#   - 'or' requires AT LEAST ONE side to be True.
#   - 'not' flips True to False and False to True.
#   - Parentheses control evaluation order, just like math.

gpa = 3.7
attendance = 0.88
score = 82
grade_level = 11
is_on_probation = False
already_warned = False

# Write your logical expressions here:


# --- Part B: Truth Table ---
# A=True,  B=True  -> A and B = ?, A or B = ?, not A = ?
# A=True,  B=False -> A and B = ?, A or B = ?, not A = ?
# A=False, B=True  -> A and B = ?, A or B = ?, not A = ?
# A=False, B=False -> A and B = ?, A or B = ?, not A = ?

