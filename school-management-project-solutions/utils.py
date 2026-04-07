# utils.py — Helper functions (SOLUTION)
# ========================================

# ──────────────────────────────────────────────────────────────────
# PRE-WRITTEN — ready to use
# ──────────────────────────────────────────────────────────────────

def get_letter_grade(score):
    """Convert a numeric score (0–100) to a letter grade. (from ex21)"""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def calculate_average(scores):
    """Return the average of a list of numbers. (from ex21)"""
    if not scores:
        return 0
    return sum(scores) / len(scores)


def format_student_id(student_id):
    """Return a zero-padded student ID string like 'STU-000342'. (from ex10)"""
    return f"STU-{student_id:06d}"


# ──────────────────────────────────────────────────────────────────
# SOLUTIONS — ex07 (type conversion) + ex22 (try/except)
# ──────────────────────────────────────────────────────────────────

def validate_gpa(gpa_str):
    """Convert a string to a valid GPA float (0.0 – 4.0).

    Solution uses:
      - float()        from ex07.py (converting weight_str)
      - try/except     from ex22.py Part C (set_gpa pattern)
      - raise          from ex22.py Part C
    """
    try:
        gpa = float(gpa_str)
    except ValueError:
        raise ValueError(f"'{gpa_str}' is not a valid number.")

    if not (0.0 <= gpa <= 4.0):
        raise ValueError("GPA must be between 0.0 and 4.0")

    return gpa


def validate_age(age_str):
    """Convert a string to a valid age integer (5 – 100).

    Solution uses:
      - int()      from ex07.py (converting score_str)
      - try/except from ex22.py Part A
    """
    try:
        age = int(age_str)
    except ValueError:
        raise ValueError(f"'{age_str}' is not a valid whole number.")

    if not (5 <= age <= 100):
        raise ValueError("Age must be between 5 and 100")

    return age


def generate_email(first_name, last_name, domain="school.edu"):
    """Return a school email: firstname.lastname@domain (all lowercase).

    Solution uses:
      - string concatenation  from ex09.py
      - .lower()              from ex09.py
      - default parameter     from ex21.py generate_email()
    """
    return (first_name + "." + last_name + "@" + domain).lower()


def summarize_scores(scores):
    """Analyse a list of scores and return a summary dictionary.

    Solution uses:
      - calculate_average()  from ex21.py
      - round()              from ex08.py
      - max() / min()        from ex19.py Part C
      - get_letter_grade()   from ex21.py
    """
    if not scores:
        return {"average": 0, "grade": "N/A", "highest": 0, "lowest": 0}

    average = round(calculate_average(scores), 2)
    return {
        "average": average,
        "grade":   get_letter_grade(average),
        "highest": max(scores),
        "lowest":  min(scores),
    }
