# Solution - Exercise 10 - f-strings

first_name = "Liam"
last_name = "Chen"
student_id = 342
average = 91.3678
attendance = 0.947

# --- Part A: Convert concatenation to f-strings ---

# 1.
print(f"Student: {first_name} {last_name}")

# 2.
print(f"ID: STU-{student_id}")

# 3.
print(f"Average Score: {round(average, 2)}")

# --- Part B: Format specifiers ---

# 4. Two decimal places
print(f"Average: {average:.2f}")

# 5. Zero-padded to 6 digits
print(f"Student ID: {student_id:06d}")

# 6. Attendance as percentage with 1 decimal place
print(f"Attendance: {attendance:.1%}")

# 7. Right-aligned name in a 20-character field
print(f"Name: {first_name + ' ' + last_name:>20}")
