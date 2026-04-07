# Solution - Exercise 09 - Combining Strings

first_name = "Emma"
last_name = "Taylor"
student_id = 10055

# 1. Full name
full_name = first_name + " " + last_name
print("Full name:", full_name)

# 2. School email (lowercase)
email = (first_name + "." + last_name + "@school.edu").lower()
print("Email:", email)

# 3. Student ID string
student_id_str = "STU-" + str(student_id)
print("Student ID:", student_id_str)

# 4. Welcome message
welcome = "Welcome, " + full_name + "! Your ID is " + student_id_str + "."
print(welcome)

# 5. Separator line (30 "=" characters)
separator = "=" * 30
print(separator)

# --- Bonus ---

# 6. Reverse the full name
reversed_name = full_name[::-1]
print("Reversed name:", reversed_name)

# 7. Full name in ALL CAPS
print("Uppercase:", full_name.upper())
