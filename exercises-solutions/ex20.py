# Solution - Exercise 20 - while Loop

# --- Part A: Input Validation ---
print("=== Score Entry ===")
while True:
    user_input = input("Enter a score between 0 and 100: ")
    if user_input.isdigit():
        score = int(user_input)
        if 0 <= score <= 100:
            print(f"Valid score entered: {score}")
            break
    print("Invalid input. Please enter a whole number between 0 and 100.")

# --- Part B: Simple Menu System ---
student_list = ["Alice Wong", "Bob Kim", "Carlos Ruiz"]

print()
while True:
    print("\n===== School Menu =====")
    print("1. View student list")
    print("2. Add a student")
    print("3. Check GPA")
    print("4. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        print("\nCurrent students:")
        for i, name in enumerate(student_list, 1):
            print(f"  {i}. {name}")

    elif choice == "2":
        new_student = input("Enter student name: ")
        student_list.append(new_student)
        print(f"{new_student} has been added.")

    elif choice == "3":
        gpa_input = input("Enter GPA (0.0 - 4.0): ")
        gpa = float(gpa_input)
        if gpa >= 3.5:
            grade = "A"
        elif gpa >= 3.0:
            grade = "B"
        elif gpa >= 2.0:
            grade = "C"
        elif gpa >= 1.0:
            grade = "D"
        else:
            grade = "F"
        print(f"GPA {gpa} -> Letter Grade: {grade}")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option, try again.")

# --- Part C: Countdown ---
print()
count = 10
while count >= 1:
    print(count)
    count -= 1
print("Blast off!")
