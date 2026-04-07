# Exercise 23 - Class
# =====================
# Topic: Class
#
# A class is a blueprint for creating objects. Each student, teacher, or course
# in the school system can be modeled as an object with its own data and behavior.
#
# Task:
#   Create a class called Student with:
#
#   Attributes (set in __init__):
#     - student_id  (int)
#     - name        (str)
#     - grade_level (int)
#     - scores      (list, starts empty if not provided)
#
#   Methods:
#     - add_score(score)
#         Appends a score to self.scores.
#         Raises ValueError if score is not between 0 and 100.
#
#     - get_average()
#         Returns the average of self.scores.
#         Returns 0 if no scores yet.
#
#     - get_letter_grade()
#         Returns the letter grade based on get_average().
#
#     - get_email(domain="school.edu")
#         Returns a generated email from the student's name.
#
#     - __str__()
#         Returns a formatted summary string, e.g.:
#         "Student[10042] Alice Wong | Grade 10 | GPA: 3.85 (B)"
#
#   Test your class:
#     1. Create two Student objects with different data.
#     2. Add several scores to each.
#     3. Print each student using print() (this calls __str__).
#     4. Print each student's email.
#     5. Test the ValueError by trying to add a score of 110.
#
# Hint:
#   - class ClassName: starts a class definition.
#   - def __init__(self, ...): is the constructor — runs when you create an object.
#   - 'self' refers to the current instance of the class.
#   - Calling a method: student.add_score(85)
#   - __str__ is a "magic method" — Python calls it automatically when you print an object.

# Write your Student class here:


# Test your class here:

