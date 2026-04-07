# Solution - Exercise 06 - Data Types

# --- Part A & B: type() checks with explanations ---

student_name = "David Park"    # str  - names are text
student_id = 10042             # int  - IDs are whole numbers, no decimals needed
average_score = 87.5           # float - scores can have decimals
has_scholarship = False        # bool - yes/no flag
grade_level = 11               # int  - grade levels are whole numbers
attendance_rate = 0.95         # float - rate is a decimal proportion

print(type(student_name))      # <class 'str'>
print(type(student_id))        # <class 'int'>
print(type(average_score))     # <class 'float'>
print(type(has_scholarship))   # <class 'bool'>
print(type(grade_level))       # <class 'int'>
print(type(attendance_rate))   # <class 'float'>

# --- Part C: New school-related variables of each type ---

school_name = "Greenwood High"   # str
total_students = 450             # int
passing_threshold = 60.0         # float
is_public_school = True          # bool
