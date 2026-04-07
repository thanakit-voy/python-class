# Solution - Exercise 24 - Inheritance

# --- Step 1: Base class ---
class Person:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def introduce(self):
        print(f"Hi, I'm {self.name}, age {self.age}.")

    def __str__(self):
        return f"Person: {self.name} ({self.email})"


# --- Step 2: Student inherits from Person ---
class Student(Person):
    def __init__(self, name, age, email, student_id, grade_level, scores=None):
        super().__init__(name, age, email)
        self.student_id = student_id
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

    def introduce(self):
        super().introduce()
        print(f"I am in grade {self.grade_level}.")

    def __str__(self):
        return f"Student[{self.student_id}]: {self.name} | Grade {self.grade_level}"


# --- Step 3: Teacher inherits from Person ---
class Teacher(Person):
    def __init__(self, name, age, email, teacher_id, subject, years_experience):
        super().__init__(name, age, email)
        self.teacher_id = teacher_id
        self.subject = subject
        self.years_experience = years_experience

    def get_seniority(self):
        if self.years_experience >= 15:
            return "Veteran"
        elif self.years_experience >= 5:
            return "Senior"
        else:
            return "Junior"

    def introduce(self):
        print(f"Hi, I'm {self.name}, age {self.age}. I teach {self.subject}.")

    def __str__(self):
        return f"Teacher[{self.teacher_id}]: {self.name} | Subject: {self.subject}"


# --- Step 4: Tests ---

student = Student(
    name="Alice Wong",
    age=16,
    email="alice.wong@school.edu",
    student_id=10042,
    grade_level=10
)

teacher = Teacher(
    name="Mr. John Smith",
    age=42,
    email="john.smith@school.edu",
    teacher_id=2001,
    subject="Mathematics",
    years_experience=17
)

# 1. introduce()
print("=== Introductions ===")
student.introduce()
print()
teacher.introduce()

# 2. __str__
print("\n=== String Representations ===")
print(student)
print(teacher)

# 3. Add scores and print average + grade
print("\n=== Student Scores ===")
student.add_score(88)
student.add_score(92)
student.add_score(79)
print(f"Average: {student.get_average():.2f}")
print(f"Letter grade: {student.get_letter_grade()}")

# 4. Teacher seniority
print("\n=== Teacher Seniority ===")
print(f"{teacher.name} is a {teacher.get_seniority()} teacher.")

# 5. isinstance checks
print("\n=== isinstance checks ===")
print("student is Student:", isinstance(student, Student))    # True
print("student is Person:", isinstance(student, Person))      # True
print("teacher is Person:", isinstance(teacher, Person))      # True
print("student is Teacher:", isinstance(student, Teacher))    # False
