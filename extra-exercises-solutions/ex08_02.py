# Solution - Extra Exercise 08_02 - Math Operators / Geometry

import math

rect_width = 8;  rect_height = 5
circle_radius = 7
tri_a = 6; tri_b = 8; tri_c = 10
principal = 5000; rate = 0.06; n = 12; years = 10

# 1. Rectangle
rect_area      = rect_width * rect_height
rect_perimeter = 2 * (rect_width + rect_height)
rect_diagonal  = math.sqrt(rect_width**2 + rect_height**2)

print("=== Rectangle ===")
print(f"Area      : {rect_area:.2f}")
print(f"Perimeter : {rect_perimeter:.2f}")
print(f"Diagonal  : {rect_diagonal:.2f}")

# 2. Circle
circle_area          = math.pi * circle_radius**2
circle_circumference = 2 * math.pi * circle_radius

print("\n=== Circle ===")
print(f"Area          : {circle_area:.2f}")
print(f"Circumference : {circle_circumference:.2f}")

# 3. Triangle — Heron's formula
s            = (tri_a + tri_b + tri_c) / 2
tri_area     = math.sqrt(s * (s - tri_a) * (s - tri_b) * (s - tri_c))

print("\n=== Triangle ===")
print(f"Area (Heron's) : {tri_area:.2f}")

# 4. Compound interest
final_amount = principal * (1 + rate / n) ** (n * years)

print("\n=== Compound Interest ===")
print(f"Starting principal : ${principal:.2f}")
print(f"After {years} years     : ${final_amount:.2f}")
print(f"Interest earned    : ${final_amount - principal:.2f}")
