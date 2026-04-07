# Solution - Extra Exercise 05_02 - Syntax / Predict the Error

# --- Block 1 ---
# Prediction: TypeError — because you can't concatenate str and int with +
# Fix: convert 5 to string or use comma
# print("Hello" + 5)
print("Hello" + str(5))   # fixed: "Hello5"
# or: print("Hello", 5)   # prints: Hello 5

# --- Block 2 ---
# Prediction: NameError — because Python is case-sensitive; 'X' is not defined, 'x' is
# Fix: use lowercase x
x = 10
print(x)                   # fixed: 10

# --- Block 3 ---
# Prediction: ValueError — int() receives a string that can't be parsed as a number
# Fix: use a numeric string
# number = int("three")
number = int("3")          # fixed
print(number)

# --- Block 4 ---
# Prediction: IndentationError — the print statement must be indented under if
# Fix: indent the print statement
if True:
    print("indented correctly")  # fixed

# --- Block 5 ---
# Prediction: ZeroDivisionError — dividing by zero is not allowed in Python
# Fix: check denominator before dividing
divisor = 0
if divisor != 0:
    result = 10 / divisor
else:
    print("Cannot divide by zero")  # fixed
