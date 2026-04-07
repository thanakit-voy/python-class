# utils.py — Helper functions
# ============================
# Some functions here are PRE-WRITTEN (you can use them directly).
# Some have TODO blocks — fill them in using what you learned in the exercises.
#
# Recommended order:
#   1. validate_gpa      (uses ex07 + ex22)
#   2. validate_age      (uses ex07 + ex22)
#   3. generate_email    (uses ex09 + ex21)
#   4. summarize_scores  (uses ex08 + ex21)


# ──────────────────────────────────────────────────────────────────
# PRE-WRITTEN — ready to use
# ──────────────────────────────────────────────────────────────────

def get_letter_grade(score):
    """Convert a numeric score (0–100) to a letter grade.

    Copied from Exercise 21 solution — get_letter_grade().
    """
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
    """Return the average of a list of numbers.

    Copied from Exercise 21 solution — calculate_average().
    Returns 0 if the list is empty.
    """
    if not scores:
        return 0
    return sum(scores) / len(scores)


def format_student_id(student_id):
    """Return a zero-padded student ID string like 'STU-000342'.

    Uses f-string format specifier from Exercise 10 (:06d).
    """
    return f"STU-{student_id:06d}"


# ──────────────────────────────────────────────────────────────────
# TODO — fill these in yourself
# ──────────────────────────────────────────────────────────────────

def validate_gpa(gpa_str):
    """Convert a string to a valid GPA float (0.0 – 4.0).

    TODO — Exercise 07 (type conversion) + Exercise 22 (try/except)
    ----------------------------------------------------------------
    Steps:
      1. Use float() to convert gpa_str to a number.
         If it cannot be converted, a ValueError is raised automatically.

      2. Check that the value is between 0.0 and 4.0 (inclusive).
         If it is out of range, raise a ValueError with a clear message:
           raise ValueError("GPA must be between 0.0 and 4.0")

      3. Return the valid float value.

    Wrap everything in a try/except ValueError so bad strings (like "abc")
    also produce a clean ValueError message.

    Hint: Look at ex07.py where you used float() to convert weight_str.
    Hint: Look at ex22.py Part C — set_gpa() does almost the same thing.

    Examples:
      validate_gpa("3.75")  → 3.75
      validate_gpa("5.0")   → raises ValueError
      validate_gpa("abc")   → raises ValueError
    """
    # TODO: write your code here
    pass


def validate_age(age_str):
    """Convert a string to a valid age integer (5 – 100).

    TODO — Exercise 07 (type conversion) + Exercise 22 (try/except)
    ----------------------------------------------------------------
    Steps:
      1. Use int() to convert age_str to a whole number.
      2. Check that the value is between 5 and 100.
         If not, raise ValueError("Age must be between 5 and 100").
      3. Return the valid integer.

    Hint: Same pattern as validate_gpa() above, but use int() not float().
    Hint: Look at ex07.py line 8 where you used int(score_str).

    Examples:
      validate_age("16")  → 16
      validate_age("200") → raises ValueError
      validate_age("abc") → raises ValueError
    """
    # TODO: write your code here
    pass


def generate_email(first_name, last_name, domain="school.edu"):
    """Return a school email: firstname.lastname@domain (all lowercase).

    TODO — Exercise 09 (string combining) + Exercise 21 (functions)
    ----------------------------------------------------------------
    Steps:
      1. Combine first_name and last_name with a "." separator.
      2. Add "@" and the domain.
      3. Convert the whole thing to lowercase using .lower().
      4. Return the result.

    Hint: Look at generate_email() in your ex21.py solution.
    Hint: In ex09.py you used the + operator to join strings.

    Examples:
      generate_email("Alice", "Wong")              → "alice.wong@school.edu"
      generate_email("Bob", "Kim", "academy.org")  → "bob.kim@academy.org"
    """
    # TODO: write your code here
    pass


def summarize_scores(scores):
    """Analyse a list of scores and return a summary dictionary.

    TODO — Exercise 08 (math), Exercise 21 (functions)
    ---------------------------------------------------
    Given a list of numeric scores, return a dict with these keys:
      "average"  → the average score, rounded to 2 decimal places
      "grade"    → the letter grade for that average (use get_letter_grade())
      "highest"  → the highest score in the list
      "lowest"   → the lowest score in the list

    If scores is empty, return:
      {"average": 0, "grade": "N/A", "highest": 0, "lowest": 0}

    Hint: Use calculate_average() defined above for the average.
    Hint: Use round(value, 2) to round to 2 decimal places (ex08.py line 13).
    Hint: Use max() and min() — you used them in ex19.py Part C.
    Hint: Use get_letter_grade() defined above.

    Example:
      summarize_scores([85, 90, 78])
      → {"average": 84.33, "grade": "B", "highest": 90, "lowest": 78}
    """
    # TODO: write your code here
    pass
