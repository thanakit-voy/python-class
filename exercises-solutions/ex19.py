# Solution - Exercise 19 - for Loop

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

# --- Part A: Numbered student list ---
print("=== Student List ===")
for i, name in enumerate(students, start=1):
    print(f"{i}. {name}")

# --- Part B: Grade book ---
print("\n=== Grade Book ===")
for subject, score in gradebook.items():
    print(f"{subject:<22}: {score}")

# --- Part C: Score calculations ---
print("\n=== Score Analysis ===")
running_total = 0
passing_count = 0
passing_scores = []

for score in scores:
    running_total += score
    print(f"Score: {score} | Running total: {running_total}")
    if score >= 80:
        passing_count += 1
    if score >= 60:
        passing_scores.append(score)

print(f"\nScores >= 80: {passing_count}")
print("Passing scores (>= 60):", passing_scores)

# Bonus: list comprehension
passing_scores_comp = [s for s in scores if s >= 60]
print("Passing scores (comprehension):", passing_scores_comp)

# --- Part D: Nested loop schedule ---
print("\n=== Class Schedule ===")
for day in days:
    for subject in classes:
        print(f"{day:<10} - {subject}")
