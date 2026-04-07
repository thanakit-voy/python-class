# Solution - Extra Exercise 07_01 - Type Conversion / Fitness Tracker

steps_str    = "8500"
distance_str = "6.2"
duration_str = "50"
height_str   = "175"
date_str     = "20240415"
user_id      = 1042

# 1. Convert steps to int
steps = int(steps_str)
print(f"Steps today: {steps}")

# 2. Convert distance to float
distance = float(distance_str)
print(f"Distance: {distance} km")

# 3. Calories burned
calories = steps * 0.04
print(f"Calories burned: {calories}")

# 4. Pace in km/h
duration = int(duration_str)
pace = distance / (duration / 60)
print(f"Pace: {round(pace, 2)} km/h")

# 5. Height in metres
height_m = int(height_str) / 100
print(f"Height: {height_m} m")

# 6. Workout ID
workout_id = "WKT-" + date_str + "-" + str(user_id)
print(f"Workout ID: {workout_id}")
