# Extra Exercise 21_01 - Function
# Topic: Function
# Scenario: Temperature & Unit Converter Library
# ================================================
#
# Build a collection of reusable conversion functions.
# Think of this as your own mini utility library.
#
# Task:
#   Write each function, then call it to test with the given examples.
#
#   1. celsius_to_fahrenheit(c)    → F = c × 9/5 + 32
#      Test: celsius_to_fahrenheit(100) → 212.0
#
#   2. fahrenheit_to_celsius(f)    → C = (f - 32) × 5/9
#      Test: fahrenheit_to_celsius(212) → 100.0
#
#   3. celsius_to_kelvin(c)        → K = c + 273.15
#      Test: celsius_to_kelvin(0) → 273.15
#
#   4. km_to_miles(km)             → miles = km × 0.621371
#      Test: km_to_miles(10) → 6.21371
#
#   5. kg_to_lbs(kg)               → lbs = kg × 2.20462
#      Test: kg_to_lbs(70) → 154.3234
#
#   6. convert(value, from_unit, to_unit)
#      A single function that routes to the correct converter above.
#      Supported: "C"→"F", "F"→"C", "C"→"K", "km"→"miles", "kg"→"lbs"
#      Return None and print a warning for unsupported conversions.
#      Test: convert(0, "C", "F") → 32.0
#            convert(100, "km", "miles") → 62.1371
#            convert(5, "km", "kg") → None + warning message
#
#   7. format_conversion(value, from_unit, to_unit)
#      Returns a nicely formatted string using convert():
#      "100 C = 212.00 F"
#      Return "Unsupported conversion." for unknown pairs.
#
# Hint:
#   - All functions should use 'return', not just print.
#   - round(result, 2) keeps results clean.
#   - For function 6, use if/elif to check the from_unit and to_unit.
#   - Functions can call other functions — function 7 calls function 6.

# Write your functions here:


# Tests:
