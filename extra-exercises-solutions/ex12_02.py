# Solution - Extra Exercise 12_02 - if/elif/else / BMI Calculator

weight_kg      = 78.0
height_cm      = 175.0
goal_weight_kg = 70.0

# --- Part A: Calculate BMI ---
height_m = height_cm / 100
bmi = round(weight_kg / (height_m ** 2), 1)

# --- Part B: Classify ---
if bmi < 18.5:
    classification = "Underweight"
elif bmi < 25.0:
    classification = "Normal weight"
elif bmi < 30.0:
    classification = "Overweight"
else:
    classification = "Obese"

# --- Part C: Advice ---
if classification == "Underweight":
    advice = "Consider consulting a nutritionist."
elif classification == "Normal weight":
    advice = "Great job! Maintain your current lifestyle."
elif classification == "Overweight":
    advice = "Try 30 mins of exercise 5 days a week."
else:
    advice = "Please consult your doctor for a health plan."

# --- Part D: Goal check ---
goal_bmi = round(goal_weight_kg / (height_m ** 2), 1)

if goal_bmi < 18.5:
    goal_label = "Underweight goal"
elif goal_bmi < 25.0:
    goal_label = "Healthy goal"
else:
    goal_label = "Still overweight goal"

# --- Print report ---
print("=" * 35)
print("       HEALTH REPORT")
print("=" * 35)
print(f"Weight      : {weight_kg} kg")
print(f"Height      : {height_cm} cm")
print(f"BMI         : {bmi}")
print(f"Category    : {classification}")
print(f"Advice      : {advice}")
print()
print(f"Goal weight : {goal_weight_kg} kg")
print(f"Goal BMI    : {goal_bmi}")
print(f"Goal status : {goal_label}")
