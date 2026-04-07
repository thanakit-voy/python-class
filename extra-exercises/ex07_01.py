# Extra Exercise 07_01 - Data Type Conversion
# Topic: Data Type Conversion
# Scenario: Fitness Tracker Data Import
# =======================================
#
# A fitness app imports daily workout data from a text log.
# All values come in as strings and need to be converted.
#
# Task:
#   The variables below are all strings (as if read from a log file).
#   Convert and calculate:
#
#   1. Convert steps_str to int. Print: "Steps today: 8500"
#
#   2. Convert distance_str to float. Print: "Distance: 6.2 km"
#
#   3. Calculate calories burned: steps × 0.04  (after converting steps)
#      Print: "Calories burned: 340.0"
#
#   4. Convert duration_str (minutes) to int.
#      Calculate pace: distance / (duration / 60)  → km per hour
#      Print: "Pace: 7.44 km/h"  (rounded to 2 decimal places)
#
#   5. The height is stored as "175" (cm). Convert it to meters (float).
#      Print: "Height: 1.75 m"
#
#   6. Build a workout ID: "WKT-" + date_str + "-" + str(user_id)
#      Print: "Workout ID: WKT-20240415-1042"
#
# Hint:
#   - int(), float(), str() are your tools.
#   - You cannot multiply a string by a float — convert first.
#   - Dividing by 60 converts minutes to hours.

steps_str    = "8500"
distance_str = "6.2"
duration_str = "50"
height_str   = "175"
date_str     = "20240415"
user_id      = 1042

# Write your conversions and calculations here:
