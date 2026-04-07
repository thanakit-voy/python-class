# Solution - Exercise 23 - Class

class Student:
    def __init__(self, student_id, name, grade_level, scores=None):
        self.student_id = student_id
        self.name = name
        self.grade_level = grade_level
        self.scores = scores if scores is not None else []

    def add_score(self, score):
        if not (0 <= score <= 100):
            raise ValueError(f"Score must be between 0 and 100, got {score}")
        self.scores.append(score)

    def get_average(self):
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)

    def get_letter_grade(self):
        avg = self.get_average()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"

    def get_email(self, domain="school.edu"):
        return self.name.replace(" ", ".").lower() + "@" + domain

    def __str__(self):
        avg = self.get_average()
        grade = self.get_letter_grade()
        return (f"Student[{self.student_id}] {self.name} | "
                f"Grade {self.grade_level} | GPA: {avg:.2f} ({grade})")


# --- Tests ---

# 1. Create two students
s1 = Student(10042, "Alice Wong", 10)
s2 = Student(10043, "Bob Kim", 11)

# 2. Add scores
s1.add_score(88)
s1.add_score(92)
s1.add_score(75)
s1.add_score(85)

s2.add_score(70)
s2.add_score(65)
s2.add_score(80)

# 3. Print students (calls __str__)
print(s1)
print(s2)

# 4. Print emails
print(s1.get_email())
print(s2.get_email("academy.org"))

# 5. Test ValueError for invalid score
try:
    s1.add_score(110)
except ValueError as e:
    print("Error:", e)
