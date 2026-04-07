# Solution - Exercise 04 - input()

full_name = input("Enter your full name: ")
age = int(input("Enter your age: "))
grade_level = int(input("Enter your grade level (1-12): "))

first_name = full_name.split()[0]

print()
print("--- Enrollment Summary ---")
print("Name      :", full_name)
print("Age       :", age)
print("Grade     :", grade_level)
print(f"Welcome to the school, {first_name}!")
