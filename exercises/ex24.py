# Exercise 24 - Inheritance
# ==========================
# Topic: Inheritance
#
# Inheritance lets a class reuse and extend another class.
# In the school system, both students and teachers share common "person" data,
# but each has unique attributes and behaviors.
#
# Task:
#   Step 1 - Base class: Person
#     Create a class Person with:
#       Attributes: name, age, email
#       Methods:
#         - __init__(self, name, age, email)
#         - introduce()  -> prints "Hi, I'm [name], age [age]."
#         - __str__()    -> returns "Person: [name] ([email])"
#
#   Step 2 - Child class: Student (inherits from Person)
#     Add to Person's attributes:
#       - student_id, grade_level, scores (list)
#     Override:
#       - __str__() -> "Student[ID]: [name] | Grade [grade_level]"
#     Add new methods:
#       - add_score(score), get_average(), get_letter_grade()
#         (same logic as ex23.py — but now the class has a proper parent)
#       - introduce()  -> call super().introduce() THEN print their grade level
#         e.g., "Hi, I'm Alice, age 16.  I am in grade 10."
#
#   Step 3 - Child class: Teacher (inherits from Person)
#     Add to Person's attributes:
#       - teacher_id, subject, years_experience
#     Override:
#       - __str__() -> "Teacher[ID]: [name] | Subject: [subject]"
#     Add new methods:
#       - get_seniority() -> returns "Junior" if years_experience < 5,
#                            "Senior" if 5-14, "Veteran" if 15+
#       - introduce()  -> "Hi, I'm [name], age [age]. I teach [subject]."
#
#   Step 4 - Test
#     1. Create one Student and one Teacher.
#     2. Call introduce() on both.
#     3. Print both using print() (calls __str__).
#     4. Add scores to the student and print their average and letter grade.
#     5. Print the teacher's seniority level.
#     6. Show that isinstance(student, Person) is True.
#
# Hint:
#   - class Child(Parent): makes Child inherit from Parent.
#   - super().__init__(...) calls the parent's constructor.
#   - super().method() calls the parent's version of a method.
#   - You can add attributes in the child's __init__ AFTER calling super().__init__().
#   - isinstance(obj, ClassName) checks if obj is an instance of ClassName
#     (including parent classes).

# Write your Person, Student, and Teacher classes here:


# Test here:

