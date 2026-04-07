# Solution - Exercise 11 - Comparison Operators

student_name = "Olivia Martin"
student_age = 16
student_gpa = 3.85
student_grade = 10
student_id_a = 10023
student_id_b = 10023
score = 74
passing_score = 70

student2_name = "Noah Davis"
student2_gpa = 3.90

# 1. Is GPA equal to 4.0?
print(student_gpa == 4.0)           # False — checks perfect GPA

# 2. Is GPA NOT equal to 4.0?
print(student_gpa != 4.0)           # True — student is not a perfect GPA holder

# 3. Is the student older than 17?
print(student_age > 17)             # False — age is 16

# 4. Is age less than or equal to 18?
print(student_age <= 18)            # True — within the standard high school range

# 5. Does the score meet the passing threshold?
print(score >= passing_score)       # True — 74 >= 70

# 6. Are the two student IDs the same?
print(student_id_a == student_id_b) # True — both are 10023

# 7. Is grade level above 9?
print(student_grade > 9)            # True — grade 10 is above 9

# 8. Is student name alphabetically before "Smith"?
print(student_name < "Smith")       # True — "O" comes before "S"

# --- Bonus ---
# 9. Which student has the higher GPA?
print(student_name if student_gpa > student2_gpa else student2_name, "has the higher GPA.")
