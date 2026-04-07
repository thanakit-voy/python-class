# Solution - Exercise 17 - Set

submitted_ids = [10001, 10023, 10042, 10055, 10023, 10001, 10077, 10042, 10088]

set_a = {10001, 10023, 10042, 10055, 10066}   # morning class
set_b = {10023, 10055, 10077, 10088, 10099}   # afternoon class

# --- Part A: Unique Submissions ---

# 1. Convert to set to remove duplicates
unique_submissions = set(submitted_ids)
print("Unique submissions:", unique_submissions)

# 2. Count unique students
print("Number of unique students who submitted:", len(unique_submissions))

# 3. Check if student 10042 submitted
print("Student 10042 submitted:", 10042 in unique_submissions)

# --- Part B: Set Operations ---

# 4. Students in BOTH classes (intersection)
both_classes = set_a & set_b
print("\nIn both classes:", both_classes)

# 5. Students in EITHER class (union)
either_class = set_a | set_b
print("In either class:", either_class)

# 6. Students ONLY in morning class (difference)
only_morning = set_a - set_b
print("Only in morning:", only_morning)

# 7. Students in one class but NOT both (symmetric difference)
exclusive = set_a ^ set_b
print("In one class only:", exclusive)

# --- Part C: Modifying Sets ---

# 8. Add student 10099 to set_a
set_a.add(10099)
print("\nAfter add:", set_a)

# 9. Remove student 10023 using discard (no error if missing)
set_a.discard(10023)
print("After discard:", set_a)

# 10. Final set_a
print("Final set_a:", set_a)
