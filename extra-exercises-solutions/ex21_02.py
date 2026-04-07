# Solution - Extra Exercise 21_02 - Function / Password Strength Checker

SPECIAL_CHARS = "!@#$%^&*()-_=+[]{}|;:',.<>?/"

def has_uppercase(password):
    return any(c.isupper() for c in password)

def has_lowercase(password):
    return any(c.islower() for c in password)

def has_digit(password):
    return any(c.isdigit() for c in password)

def has_special(password):
    return any(c in SPECIAL_CHARS for c in password)

def is_long_enough(password, min_length=8):
    return len(password) >= min_length

def get_strength(password):
    score = 0
    if has_uppercase(password):   score += 1
    if has_lowercase(password):   score += 1
    if has_digit(password):       score += 1
    if has_special(password):     score += 1
    if is_long_enough(password):  score += 1
    return score

def get_strength_label(password):
    score = get_strength(password)
    if score == 0:    return "Very Weak"
    elif score <= 2:  return "Weak"
    elif score == 3:  return "Fair"
    elif score == 4:  return "Strong"
    else:             return "Very Strong"

def check_password(password):
    score = get_strength(password)
    label = get_strength_label(password)
    print(f"Password  : {'*' * len(password)}")
    print(f"Length    : {len(password)}")
    print(f"Uppercase : {'✓' if has_uppercase(password) else '✗'}")
    print(f"Lowercase : {'✓' if has_lowercase(password) else '✗'}")
    print(f"Digit     : {'✓' if has_digit(password) else '✗'}")
    print(f"Special   : {'✓' if has_special(password) else '✗'}")
    print(f"Strength  : {label} ({score}/5)")
    print()

# --- Tests ---
for pwd in ["hello", "Hello1", "Hello1!", "C0mpl3x!Pass"]:
    check_password(pwd)
