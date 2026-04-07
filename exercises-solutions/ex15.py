# Solution - Exercise 15 - List

student_list = ["Alice Wong", "Bob Kim", "Carlos Ruiz", "Diana Ross", "Eva Green", "Frank Xu"]

# 1. Print the entire list
print("Full list:", student_list)

# 2. First student
print("First student:", student_list[0])

# 3. Last student using negative indexing
print("Last student:", student_list[-1])

# 4. Students at index 1 and 3
print("Index 1:", student_list[1])
print("Index 3:", student_list[3])

# 5. Slice: first 3 students
print("First 3:", student_list[:3])

# 6. Add new student to the end
student_list.append("Zara Ahmed")
print("After append:", student_list)

# 7. Insert at index 2
student_list.insert(2, "Ben Carter")
print("After insert:", student_list)

# 8. Remove "Diana Ross"
student_list.remove("Diana Ross")
print("After remove:", student_list)

# 9. Sort alphabetically
student_list.sort()
print("Sorted:", student_list)

# 10. Total number of students
print("Total students:", len(student_list))

# 11. Index of "Carlos Ruiz"
print("Index of Carlos Ruiz:", student_list.index("Carlos Ruiz"))

# 12. Check if "Alice Wong" is in the list
print("Alice Wong in list:", "Alice Wong" in student_list)

# --- Bonus ---
# 13. Zip with scores
sorted_students = sorted(["Alice Wong", "Bob Kim", "Carlos Ruiz", "Eva Green", "Frank Xu", "Zara Ahmed", "Ben Carter"])
scores = [88, 92, 75, 85, 90, 78, 95]

print()
print("Student - Score pairs:")
for student, score in zip(student_list, scores):
    print(f"  {student}: {score}")
