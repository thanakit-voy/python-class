# Solution - Exercise 05 - Syntax
# Errors fixed:
#   1. Missing closing quote on student_name string
#   2. Missing colon at end of if statement
#   3. Missing closing quote inside print("Course registered successfully!)
#   4. Typo: credts -> credits

student_name = "Carol White"           # fix 1: added closing "
course_name = 'Introduction to Python'
credits = 3

if credits > 0:                        # fix 2: added colon
    print("Course registered successfully!")  # fix 3: added closing "
    print("Student:", student_name)
    print("Course: ", course_name)
    print("Credits:", credits)         # fix 4: corrected variable name
