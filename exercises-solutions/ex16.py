# Solution - Exercise 16 - Tuple

# --- Part A: Fixed School Data ---

subjects = ("Mathematics", "English", "Science", "History", "Physical Education")

# 1. Already created above

# 2. First and last subject
print("First subject:", subjects[0])
print("Last subject:", subjects[-1])

# 3. Number of subjects
print("Number of subjects:", len(subjects))

# 4. Check if "Mathematics" is in the tuple
print("Mathematics in subjects:", "Mathematics" in subjects)

# 5. Try to change the first element
# subjects[0] = "Art"
# TypeError: 'tuple' object does not support item assignment
# Tuples are immutable — once created, their contents cannot be changed.

# --- Part B: Student Record as Tuple ---

# 6. Create a student record tuple
student_record = (10042, "Alice Wong", 10, 3.85)

# 7. Unpack into separate variables
student_id, full_name, grade_level, gpa = student_record
print(f"\nStudent ID : {student_id}")
print(f"Name       : {full_name}")
print(f"Grade Level: {grade_level}")
print(f"GPA        : {gpa}")

# 8. Unpack ignoring grade_level
student_id, name, _, gpa = student_record
print(f"\nUnpacked (ignoring grade): ID={student_id}, Name={name}, GPA={gpa}")

# --- Part C: Tuple of Tuples ---

# 9. List of student record tuples
students = [
    (10042, "Alice Wong", 10, 3.85),
    (10043, "Bob Kim", 11, 3.50),
    (10044, "Carlos Ruiz", 9, 3.20),
]

# 10. Name from the second record (index 1, name at position 1)
print("\nSecond student's name:", students[1][1])
