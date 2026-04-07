# Solution - Exercise 21 - Function

def get_letter_grade(score):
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
    if not scores:
        return 0
    return sum(scores) / len(scores)


def generate_email(first_name, last_name, domain="school.edu"):
    return f"{first_name.lower()}.{last_name.lower()}@{domain}"


def is_honor_roll(gpa, attendance):
    return gpa >= 3.5 and attendance >= 0.90


def create_student_summary(name, scores):
    avg = calculate_average(scores)
    grade = get_letter_grade(avg)
    return f"Student: {name} | Avg: {avg:.2f} | Grade: {grade}"


# Bonus
def format_student_id(student_id):
    return f"STU-{student_id:06d}"


# --- Tests ---
print(get_letter_grade(95))    # A
print(get_letter_grade(82))    # B
print(get_letter_grade(55))    # F

print(calculate_average([80, 90, 70]))   # 80.0
print(calculate_average([]))             # 0

print(generate_email("Alice", "Johnson"))              # alice.johnson@school.edu
print(generate_email("Bob", "Kim", "academy.org"))     # bob.kim@academy.org

print(is_honor_roll(3.7, 0.92))   # True
print(is_honor_roll(3.7, 0.85))   # False

print(create_student_summary("Alice", [88, 92, 75, 85, 90]))

print(format_student_id(342))    # STU-000342
