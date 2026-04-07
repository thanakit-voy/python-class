# Solution - Exercise 12 - Making Decisions (if / elif / else)

score = 85
gpa = 3.7
attendance_rate = 0.92
is_clean_record = True
credit_hours = 9

# --- Part A: Grade Letter ---
if score >= 90:
    letter = "A"
elif score >= 80:
    letter = "B"
elif score >= 70:
    letter = "C"
elif score >= 60:
    letter = "D"
else:
    letter = "F"

print(f"Score: {score} -> Grade: {letter}")

# --- Part B: Scholarship Eligibility ---
if gpa >= 3.5 and attendance_rate >= 0.90 and is_clean_record:
    print("Eligible for scholarship")
else:
    print("Not eligible")

# --- Part C: Enrollment Status ---
if credit_hours >= 12:
    status = "Full-time"
elif credit_hours >= 6:
    status = "Part-time"
elif credit_hours >= 1:
    status = "Light load"
else:
    status = "Not enrolled"

print(f"Enrollment status: {status}")
