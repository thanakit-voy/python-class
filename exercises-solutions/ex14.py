# Solution - Exercise 14 - Logical Operators

gpa = 3.7
attendance = 0.88
score = 82
grade_level = 11
is_on_probation = False
already_warned = False

# 1. Honor roll: GPA >= 3.5 AND attendance >= 0.90
honor_roll = gpa >= 3.5 and attendance >= 0.90
print("Honor roll eligible:", honor_roll)       # False (attendance too low)

# 2. Exempt from final: score >= 85 AND attendance >= 0.95
exam_exempt = score >= 85 and attendance >= 0.95
print("Exam exempt:", exam_exempt)              # False (score and attendance both fail)

# 3. Needs academic support: GPA < 2.5 OR score < 60
needs_support = gpa < 2.5 or score < 60
print("Needs academic support:", needs_support) # False

# 4. NOT on probation
not_on_probation = not is_on_probation
print("Not on probation:", not_on_probation)    # True

# 5. Can register for advanced course
can_register = gpa >= 3.0 and not is_on_probation and grade_level >= 10
print("Can register for advanced course:", can_register)  # True

# 6. Should send warning letter
send_warning = (attendance < 0.75 or score < 55) and not already_warned
print("Send warning letter:", send_warning)     # False

# --- Part B: Truth Table ---
# A=True,  B=True  -> A and B = True,  A or B = True,  not A = False
# A=True,  B=False -> A and B = False, A or B = True,  not A = False
# A=False, B=True  -> A and B = False, A or B = True,  not A = True
# A=False, B=False -> A and B = False, A or B = False, not A = True

print()
print("--- Truth Table ---")
for a in [True, False]:
    for b in [True, False]:
        print(f"A={str(a):<5} B={str(b):<5} | and={str(a and b):<5} or={str(a or b):<5} not A={not a}")
