# Extra Exercise 12_02 - Making Decisions
# Topic: if / elif / else
# Scenario: BMI Calculator & Health Advisor
# ============================================
#
# A health app calculates BMI and gives personalised feedback.
#
# Task:
#   Part A — Calculate BMI:
#     BMI = weight_kg / (height_m ** 2)
#     Round to 1 decimal place.
#
#   Part B — Classify:
#     BMI < 18.5              → "Underweight"
#     18.5 ≤ BMI < 25.0      → "Normal weight"
#     25.0 ≤ BMI < 30.0      → "Overweight"
#     BMI ≥ 30.0             → "Obese"
#
#   Part C — Personalised advice (nested if/else):
#     If Underweight → "Consider consulting a nutritionist."
#     If Normal      → "Great job! Maintain your current lifestyle."
#     If Overweight  → "Try 30 mins of exercise 5 days a week."
#     If Obese       → "Please consult your doctor for a health plan."
#
#   Part D — Add a goal check:
#     Ask the user their goal weight. Calculate what BMI they would have
#     at their goal weight. Print whether the goal is:
#       "Healthy goal" (target BMI between 18.5 and 24.9)
#       "Underweight goal" (target BMI < 18.5)
#       "Still overweight goal" (target BMI ≥ 25.0)
#
#   Print a health report summary with all values.
#
# Hint:
#   - height in METERS: if user enters cm, divide by 100.
#   - You can nest if/elif/else inside another if block.

weight_kg = 78.0
height_cm = 175.0
goal_weight_kg = 70.0

# Write your logic here:
