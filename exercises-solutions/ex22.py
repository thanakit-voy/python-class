# Solution - Exercise 22 - try / except

students = ["Alice", "Bob", "Carlos"]
gradebook = {"Math": 90, "English": 85}
num_exams = 0

# --- Part A: Basic Error Handling ---

# 1. ValueError — converting string to int
print("=== 1. ValueError ===")
user_input = "abc"
try:
    value = int(user_input)
    print("Converted:", value)
except ValueError:
    print("Please enter a valid whole number.")

# 2. IndexError — accessing a list out of bounds
print("\n=== 2. IndexError ===")
try:
    print(students[10])
except IndexError:
    print("That student index does not exist.")

# 3. ZeroDivisionError — dividing by zero
print("\n=== 3. ZeroDivisionError ===")
total_score = 450
try:
    average = total_score / num_exams
    print("Average:", average)
except ZeroDivisionError:
    print("Cannot divide by zero — number of exams must be > 0.")

# 4. KeyError — missing dictionary key
print("\n=== 4. KeyError ===")
try:
    score = gradebook["Science"]
    print("Science score:", score)
except KeyError:
    print("That subject is not in the gradebook.")

# --- Part B: try / except / else / finally ---
print("\n=== 5. else / finally ===")
gpa_input = "3.85"
try:
    gpa = float(gpa_input)
    if not (0.0 <= gpa <= 4.0):
        raise ValueError("GPA out of range")
except ValueError:
    print("Invalid GPA value.")
else:
    print(f"GPA recorded successfully: {gpa}")
finally:
    print("Attempt complete.")

# --- Part C: Raising Exceptions ---
print("\n=== 6. Raising exceptions ===")

def set_gpa(value):
    if not (0.0 <= value <= 4.0):
        raise ValueError("GPA must be between 0.0 and 4.0")
    return value

try:
    set_gpa(5.0)
except ValueError as e:
    print("Error:", e)

# Valid call
try:
    gpa = set_gpa(3.5)
    print("GPA set to:", gpa)
except ValueError as e:
    print("Error:", e)
