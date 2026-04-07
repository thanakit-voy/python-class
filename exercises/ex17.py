# Exercise 17 - Set
# ===================
# Topic: Set
#
# A set stores UNIQUE items only — perfect for tracking which students
# have submitted assignments or which courses are offered.
# Sets are unordered and do not allow duplicates.
#
# Task:
#   Part A - Unique Submissions
#     The list below has duplicates (some students submitted twice by mistake).
#     1. Convert submitted_ids to a set to remove duplicates.
#     2. Print how many unique students submitted.
#     3. Check if student 10042 is in the set.
#
#   Part B - Set Operations
#     Use set_a (morning class) and set_b (afternoon class) to:
#     4. Find students in BOTH classes (intersection).
#     5. Find students in EITHER class (union).
#     6. Find students ONLY in the morning class (difference).
#     7. Find students in one class but NOT both (symmetric difference).
#
#   Part C - Modifying Sets
#     8. Add student ID 10099 to set_a.
#     9. Remove student ID 10023 from set_a (use discard so it won't error
#        if the ID doesn't exist).
#     10. Print the final set_a.
#
# Hint:
#   - Sets are created with set() or curly braces: {1, 2, 3}
#   - Do NOT use {} for an empty set — that creates a dict. Use set() instead.
#   - & = intersection, | = union, - = difference, ^ = symmetric difference
#   - .discard() is safer than .remove() — it won't raise an error if missing.

submitted_ids = [10001, 10023, 10042, 10055, 10023, 10001, 10077, 10042, 10088]

set_a = {10001, 10023, 10042, 10055, 10066}   # morning class
set_b = {10023, 10055, 10077, 10088, 10099}   # afternoon class

# Write your solutions here:

