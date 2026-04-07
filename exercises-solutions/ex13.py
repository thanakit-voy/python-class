# Solution - Exercise 13 - More Math Operators (+=, -=, *=, /=)

total_score = 78
gpa = 3.60
attendance_percent = 95
assignments_done = 12

# 1. Add 5 bonus points
total_score += 5
print("After bonus (+5):", total_score)

# 2. Subtract 3 late penalty points
total_score -= 3
print("After penalty (-3):", total_score)

# 3. Multiply GPA by adjustment factor
gpa *= 1.05
print(f"Adjusted GPA: {gpa:.4f}")

# 4. Convert attendance from whole number to decimal
attendance_percent /= 100
print("Attendance (decimal):", attendance_percent)

# 5. Add 2 more completed assignments
assignments_done += 2
print("Assignments done:", assignments_done)

# --- Bonus: Weekly score accumulator ---
print()
print("Weekly score progress:")
weekly_score = 0
for week in range(1, 6):
    weekly_score += 10
    print(f"  Week {week}: {weekly_score}")
