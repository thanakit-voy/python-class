# Exercise 18 - Dictionary
# ==========================
# Topic: Dictionary
#
# A dictionary stores data as key-value pairs — ideal for a student profile
# where each piece of information has a label (key).
#
# Task:
#   Part A - Student Profile
#     1. Create a dictionary 'student' with keys:
#        "id", "name", "grade", "gpa", "courses", "is_enrolled"
#        Fill in realistic values (courses should be a list).
#     2. Print the student's name and GPA.
#     3. Add a new key "email" with a generated school email.
#     4. Update the GPA to 3.95.
#     5. Remove the "is_enrolled" key using pop() and print the removed value.
#     6. Print all keys.
#     7. Print all values.
#     8. Print all key-value pairs using .items().
#
#   Part B - Grade Book
#     9. Create a dictionary 'gradebook' where keys are subject names
#        and values are scores (at least 4 subjects).
#     10. Print the subject with the highest score.
#         (Hint: use max() with the gradebook)
#     11. Calculate the average score across all subjects.
#     12. Add a new subject "Physical Education" with score 88.
#
#   Part C - Nested Dictionary
#     13. Create a dictionary 'classroom' where each key is a student name
#         and each value is another dictionary with "grade" and "gpa".
#         Include at least 3 students.
#     14. Print the GPA of the second student.
#
# Hint:
#   - Access values: dict["key"] or dict.get("key", default)
#   - .get() is safer — it returns None (or a default) instead of raising an error.
#   - max(dict, key=dict.get) finds the key with the highest value.
#   - sum(dict.values()) / len(dict) calculates average of all values.

# Write your solutions here:

