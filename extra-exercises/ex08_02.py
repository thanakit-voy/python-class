# Extra Exercise 08_02 - Math Operators
# Topic: Math Operators
# Scenario: Geometry Calculator
# ================================
#
# A geometry tutoring app needs to calculate properties of shapes.
# Use the math module for pi and square root.
#
# Task:
#   import math  (already done for you — use math.pi and math.sqrt)
#
#   1. Rectangle:
#      - Area    = width × height
#      - Perimeter = 2 × (width + height)
#      - Diagonal  = sqrt(width² + height²)
#        Hint: width**2 is width squared. math.sqrt() gives the square root.
#
#   2. Circle:
#      - Area         = π × radius²
#      - Circumference = 2 × π × radius
#      Hint: use math.pi for π.
#
#   3. Triangle (given 3 sides a, b, c — Heron's formula):
#      - s = (a + b + c) / 2
#      - Area = sqrt(s × (s-a) × (s-b) × (s-c))
#
#   4. Compound interest:
#      Final = principal × (1 + rate/n) ** (n × years)
#      where n = number of times compounded per year
#      Print: how much $5000 grows to at 6% annual interest,
#             compounded monthly (n=12), over 10 years.
#
#   Print all results rounded to 2 decimal places.
#
# Hint:
#   - math.sqrt(x) returns the square root of x.
#   - math.pi is the constant π (3.14159...).
#   - ** is the exponent operator: 2**3 = 8.

import math

rect_width  = 8
rect_height = 5

circle_radius = 7

tri_a = 6
tri_b = 8
tri_c = 10

principal = 5000
rate      = 0.06
n         = 12
years     = 10

# Write your calculations here:
