# Solution - Exercise 18 - Dictionary

# --- Part A: Student Profile ---

# 1. Create the student dictionary
student = {
    "id": 10042,
    "name": "Alice Wong",
    "grade": 10,
    "gpa": 3.85,
    "courses": ["Mathematics", "English", "Science"],
    "is_enrolled": True
}

# 2. Print name and GPA
print("Name:", student["name"])
print("GPA:", student["gpa"])

# 3. Add email
student["email"] = (student["name"].replace(" ", ".") + "@school.edu").lower()
print("Email:", student["email"])

# 4. Update GPA
student["gpa"] = 3.95
print("Updated GPA:", student["gpa"])

# 5. Remove is_enrolled and print the removed value
removed = student.pop("is_enrolled")
print("Removed value:", removed)

# 6. All keys
print("Keys:", list(student.keys()))

# 7. All values
print("Values:", list(student.values()))

# 8. All key-value pairs
print("\nAll entries:")
for key, value in student.items():
    print(f"  {key}: {value}")

# --- Part B: Grade Book ---

# 9. Grade book dictionary
gradebook = {
    "Mathematics": 90,
    "English": 85,
    "Science": 78,
    "History": 88
}

# 10. Subject with highest score
best_subject = max(gradebook, key=gradebook.get)
print(f"\nHighest score: {best_subject} ({gradebook[best_subject]})")

# 11. Average score
avg = sum(gradebook.values()) / len(gradebook)
print(f"Average score: {avg:.2f}")

# 12. Add Physical Education
gradebook["Physical Education"] = 88
print("Updated gradebook:", gradebook)

# --- Part C: Nested Dictionary ---

# 13. Nested student dictionary
classroom = {
    "Alice Wong": {"grade": 10, "gpa": 3.85},
    "Bob Kim":    {"grade": 11, "gpa": 3.50},
    "Carlos Ruiz": {"grade": 9,  "gpa": 3.20},
}

# 14. GPA of second student
students_list = list(classroom.keys())
second_student = students_list[1]
print(f"\n{second_student}'s GPA:", classroom[second_student]["gpa"])
