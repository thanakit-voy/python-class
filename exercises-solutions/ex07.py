# Solution - Exercise 07 - Data Type Conversion

score_str = "92"
weight_str = "0.4"
student_id = 10042
is_active_str = "True"

# 1. Convert score_str to int
score = int(score_str)
print("Score (int):", score)

# 2. Convert weight_str to float
weight = float(weight_str)
print("Weight (float):", weight)

# 3. Weighted score
weighted_score = score * weight
print("Weighted score:", weighted_score)

# 4. Convert student_id to string with prefix
student_id_str = "STU-" + str(student_id)
print("Student ID string:", student_id_str)

# 5. Convert "True" string to actual boolean
is_active = is_active_str == "True"
print("Is active (bool):", is_active)
print("Type:", type(is_active))
