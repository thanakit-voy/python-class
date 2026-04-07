# models.py — Student and Teacher classes (PRE-WRITTEN — do not modify)
# ======================================================================
# These classes come directly from your Exercise 23 and Exercise 24 solutions.
# Look familiar? That's the point — you already wrote this logic!
#
# Exercise 23 → Student class
# Exercise 24 → Person base class, Student and Teacher with inheritance


class Person:
    """Base class for all people in the school system. (from ex24)"""

    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def introduce(self):
        return f"Hi, I'm {self.name}, age {self.age}."

    def __str__(self):
        return f"Person: {self.name} ({self.email})"


class Student(Person):
    """Represents a student. Inherits from Person. (from ex23 + ex24)"""

    def __init__(self, name, age, email, student_id, grade_level, gpa=0.0):
        super().__init__(name, age, email)
        self.student_id = student_id
        self.grade_level = grade_level
        self.gpa = gpa

    def get_letter_grade(self):
        """Convert GPA (0.0–4.0) to a letter grade. (from ex12, ex21)"""
        if self.gpa >= 3.7:
            return "A"
        elif self.gpa >= 3.3:
            return "B+"
        elif self.gpa >= 3.0:
            return "B"
        elif self.gpa >= 2.7:
            return "C+"
        elif self.gpa >= 2.0:
            return "C"
        else:
            return "F"

    def is_honor_roll(self):
        """Return True if GPA >= 3.5. (from ex21 is_honor_roll)"""
        return self.gpa >= 3.5

    def format_id(self):
        """Return zero-padded ID string e.g. STU-000042. (from ex10, ex21)"""
        return f"STU-{self.student_id:06d}"

    def __str__(self):
        return (f"Student[{self.format_id()}]: {self.name} | "
                f"Grade {self.grade_level} | GPA {self.gpa:.2f} ({self.get_letter_grade()})")


class Teacher(Person):
    """Represents a teacher. Inherits from Person. (from ex24)"""

    def __init__(self, name, age, email, teacher_id, subject, years_experience):
        super().__init__(name, age, email)
        self.teacher_id = teacher_id
        self.subject = subject
        self.years_experience = years_experience

    def get_seniority(self):
        """Return seniority level based on years of experience. (from ex24)"""
        if self.years_experience >= 15:
            return "Veteran"
        elif self.years_experience >= 5:
            return "Senior"
        else:
            return "Junior"

    def format_id(self):
        """Return formatted teacher ID e.g. TCH-0001. (from ex10)"""
        return f"TCH-{self.teacher_id:04d}"

    def __str__(self):
        return (f"Teacher[{self.format_id()}]: {self.name} | "
                f"{self.subject} | {self.get_seniority()}")
