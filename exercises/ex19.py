# Exercise 19 - for Loop
# ========================
# Topic: for Loop
#
# The school's report system needs to process lists of students and grades.
# A for loop lets you repeat an action for every item in a collection.
#
# Task:
#   Part A - Iterating over a list
#     1. Loop through 'students' and print each name with a number prefix:
#        1. Alice Wong
#        2. Bob Kim
#        ...
#        (Hint: use enumerate())
#
#   Part B - Iterating over a dictionary
#     2. Loop through 'gradebook' and print each subject and its score:
#        Mathematics : 90
#        English     : 85
#        ...
#
#   Part C - Calculations in a loop
#     3. Loop through 'scores' and print a running total after each score.
#     4. Count how many scores are 80 or above (use a counter variable).
#     5. Collect all passing scores (>= 60) into a new list using a loop.
#        (Bonus: also try this with a list comprehension)
#
#   Part D - Nested loop
#     6. You have a list of classes and a list of days. Print a schedule
#        showing every class for every day:
#        Monday    - Mathematics
#        Monday    - English
#        Tuesday   - Mathematics
#        ...
#
# Hint:
#   - for item in collection: iterates over each item.
#   - enumerate(list) gives both index and value: for i, val in enumerate(list)
#   - dict.items() gives both key and value: for key, val in dict.items()
#   - range(n) generates numbers 0 to n-1.
#   - A nested loop is a loop inside another loop.

students = ["Alice Wong", "Bob Kim", "Carlos Ruiz", "Diana Ross", "Eva Green"]

gradebook = {
    "Mathematics": 90,
    "English": 85,
    "Science": 78,
    "History": 88,
    "Physical Education": 92
}

scores = [55, 80, 92, 47, 76, 88, 61, 95, 70, 83]

classes = ["Mathematics", "English", "Science"]
days = ["Monday", "Tuesday", "Wednesday"]

# Write your solutions here:

