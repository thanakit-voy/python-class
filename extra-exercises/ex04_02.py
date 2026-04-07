# Extra Exercise 04_02 - input()
# Topic: input()
# Scenario: Unit Converter
# ==========================
#
# Build a simple unit converter that takes a number from the user
# and converts it into multiple units.
#
# Task:
#   Part A — Distance Converter
#     Ask: "Enter distance in kilometres: "
#     Convert and print:
#       - Miles      (1 km = 0.621371 miles)
#       - Meters     (1 km = 1000 m)
#       - Feet       (1 km = 3280.84 feet)
#
#   Part B — Temperature Converter
#     Ask: "Enter temperature in Celsius: "
#     Convert and print:
#       - Fahrenheit  (F = C × 9/5 + 32)
#       - Kelvin      (K = C + 273.15)
#
# Expected output (example for Part A with input 5):
#   --- Distance Conversion ---
#   5.0 km = 3.107 miles
#   5.0 km = 5000.0 meters
#   5.0 km = 16404.2 feet
#
# Hint:
#   - input() always returns a string — convert it to float before calculating.
#   - Store the conversion factors in variables with clear names.
#   - Use round(value, 3) to avoid too many decimal places.
