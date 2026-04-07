# Solution - Extra Exercise 22_01 - try/except / Robust Calculator

def safe_calculate(a_str, operator, b_str):
    try:
        a = float(a_str)
        b = float(b_str)
    except ValueError as e:
        return (None, f"Invalid number: {e}")

    try:
        if operator == "+":   result = a + b
        elif operator == "-": result = a - b
        elif operator == "*": result = a * b
        elif operator == "/": result = a / b
        elif operator == "%": result = a % b
        elif operator == "**":result = a ** b
        else:
            return (None, f"Unknown operator: '{operator}'")
    except ZeroDivisionError:
        return (None, "Error: division by zero")

    return (result, None)


def parse_expression(text):
    parts = text.strip().split()
    if len(parts) != 3:
        raise ValueError(f"Expected format: 'number operator number', got: '{text}'")
    return parts[0], parts[1], parts[2]


# --- Part A: Unit tests ---
print("=== Unit Tests ===")
test_cases = [
    ("10", "+", "5"),
    ("10", "-", "3"),
    ("4",  "*", "7"),
    ("10", "/", "2"),
    ("10", "/", "0"),
    ("10", "%", "3"),
    ("2",  "**","8"),
    ("abc","+", "5"),
    ("10", "^", "2"),
]
for a, op, b in test_cases:
    value, err = safe_calculate(a, op, b)
    if err:
        print(f"  {a} {op} {b} → ERROR: {err}")
    else:
        print(f"  {a} {op} {b} = {value}")

# --- Part B: Interactive loop ---
print("\n=== Calculator (type 'quit' to exit) ===")
while True:
    expression = input("Enter expression (e.g. 10 + 5): ").strip()
    if expression.lower() == "quit":
        break
    try:
        a_str, operator, b_str = parse_expression(expression)
        value, err = safe_calculate(a_str, operator, b_str)
        if err:
            print(f"Error: {err}")
        else:
            print(f"Result: {value}")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")
