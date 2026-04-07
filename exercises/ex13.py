# Exercise 13 - More Math Operators (+=, -=, *=, /=)
# =====================================================
# Topic: Augmented Assignment Operators
#
# A student's academic record changes over a semester. Instead of rewriting
# the full expression each time, use augmented assignment operators to update values.
#
# Task:
#   Start with the initial values below and apply each change using
#   +=, -=, *=, /= (do NOT rewrite as score = score + 5, etc.)
#
#   1. The student scored 5 extra bonus points -> add to total_score
#   2. A late penalty of 3 points was applied  -> subtract from total_score
#   3. The school multiplied all GPAs by 1.05 for an adjustment -> multiply gpa
#   4. Attendance percentage is stored as a whole number (95).
#      Convert it to a decimal (divide by 100) -> divide attendance_percent
#   5. The student completed 2 more assignments -> add to assignments_done
#   6. Print all updated values with clear labels.
#
# Bonus:
#   7. Using a loop and +=, simulate a student earning +10 points per week
#      for 5 weeks, starting from 0. Print the score after each week.
#
# Hint:
#   - x += 5  is exactly the same as  x = x + 5
#   - These operators modify the variable in-place.
#   - For the bonus, you'll need a for loop (preview of ex18.py!).

total_score = 78
gpa = 3.60
attendance_percent = 95
assignments_done = 12

# Apply changes here:

