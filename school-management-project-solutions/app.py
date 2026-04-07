# app.py — Flask Application (SOLUTION)
# =======================================
# How to run:
#   pip install flask
#   py app.py
#   Open http://127.0.0.1:5000

from flask import Flask, render_template, request, redirect, url_for, flash, abort
import db
from models import Student, Teacher
from utils import (
    validate_gpa, validate_age, generate_email,
    get_letter_grade, calculate_average, summarize_scores,
    format_student_id,
)

app = Flask(__name__)
app.secret_key = "school-secret-key-2024"


# ── Reverse-proxy support ─────────────────────────────────────────────────────
PROXY_PREFIX = "/proxy/5000"   # ← change port number if needed, or set "" for local

class _ReverseProxied:
    def __init__(self, app, prefix):
        self.app    = app
        self.prefix = prefix.rstrip("/")

    def __call__(self, environ, start_response):
        if self.prefix:
            environ["SCRIPT_NAME"] = self.prefix
            path = environ.get("PATH_INFO", "")
            if path.startswith(self.prefix):
                environ["PATH_INFO"] = path[len(self.prefix):] or "/"
        return self.app(environ, start_response)

app.wsgi_app = _ReverseProxied(app.wsgi_app, PROXY_PREFIX)
# ─────────────────────────────────────────────────────────────────────────────


# ══════════════════════════════════════════════════════════════════
# Route 0 — Dashboard  (PRE-WRITTEN)
# ══════════════════════════════════════════════════════════════════

@app.route("/")
def index():
    stats = db.get_stats()
    return render_template("index.html", stats=stats)


# ══════════════════════════════════════════════════════════════════
# Route 1 — List all students
# ex15 (list) + ex19 (for loop concept)
# ══════════════════════════════════════════════════════════════════

@app.route("/students")
def list_students():
    students = db.get_all_students()
    return render_template("students/list.html", students=students)


# ══════════════════════════════════════════════════════════════════
# Route 2 — View student profile
# ex18 (dict access) + ex23/24 (class instantiation)
# ══════════════════════════════════════════════════════════════════

@app.route("/students/<int:student_id>")
def student_profile(student_id):
    row = db.get_student_by_id(student_id)
    if row is None:
        abort(404)

    student = Student(
        name=row["name"],
        age=row["age"],
        email=row["email"],
        student_id=row["id"],
        grade_level=row["grade_level"],
        gpa=row["gpa"],
    )

    subjects = db.get_student_subjects(student_id)

    return render_template("students/profile.html",
                           student=student, subjects=subjects)


# ══════════════════════════════════════════════════════════════════
# Route 3 — Add student
# ex07 (type conversion) + ex22 (try/except)
# ══════════════════════════════════════════════════════════════════

@app.route("/students/add", methods=["GET", "POST"])
def add_student():
    if request.method == "GET":
        return render_template("students/add.html")

    # Read all form fields (they arrive as strings — ex04, ex07)
    name            = request.form["name"]
    age_str         = request.form["age"]
    email           = request.form["email"]
    grade_level_str = request.form["grade_level"]
    gpa_str         = request.form["gpa"]

    # Validate and convert (ex07 type conversion + ex22 try/except)
    try:
        age         = validate_age(age_str)
        grade_level = int(grade_level_str)
        gpa         = validate_gpa(gpa_str)
    except ValueError as e:
        flash(str(e), "error")
        return redirect(url_for("add_student"))

    db.add_student(name, age, email, grade_level, gpa)
    flash(f"Student '{name}' added successfully!", "success")
    return redirect(url_for("list_students"))


# ══════════════════════════════════════════════════════════════════
# Route 4 — Update student GPA
# ex13 (augmented assignment concept) + ex22 (try/except)
# ══════════════════════════════════════════════════════════════════

@app.route("/students/<int:student_id>/update-gpa", methods=["POST"])
def update_gpa(student_id):
    gpa_str = request.form["gpa"]

    try:
        new_gpa = validate_gpa(gpa_str)     # ex22 Part C pattern
    except ValueError as e:
        flash(str(e), "error")
        return redirect(url_for("student_profile", student_id=student_id))

    db.update_student_gpa(student_id, new_gpa)
    flash("GPA updated successfully!", "success")
    return redirect(url_for("student_profile", student_id=student_id))


# ══════════════════════════════════════════════════════════════════
# Route 5 — Delete student  (3 lines)
# ══════════════════════════════════════════════════════════════════

@app.route("/students/<int:student_id>/delete", methods=["POST"])
def delete_student(student_id):
    db.delete_student(student_id)
    flash("Student deleted.", "success")
    return redirect(url_for("list_students"))


# ══════════════════════════════════════════════════════════════════
# Route 6 — List all teachers
# same pattern as Route 1
# ══════════════════════════════════════════════════════════════════

@app.route("/teachers")
def list_teachers():
    teachers = db.get_all_teachers()
    return render_template("teachers/list.html", teachers=teachers)


# ══════════════════════════════════════════════════════════════════
# Route 7 — View teacher profile
# same pattern as Route 2 + ex24 (Teacher class)
# ══════════════════════════════════════════════════════════════════

@app.route("/teachers/<int:teacher_id>")
def teacher_profile(teacher_id):
    row = db.get_teacher_by_id(teacher_id)
    if row is None:
        abort(404)

    teacher = Teacher(
        name=row["name"],
        age=row["age"],
        email=row["email"],
        teacher_id=row["id"],
        subject=row["subject"],
        years_experience=row["years_experience"],
    )

    return render_template("teachers/profile.html", teacher=teacher)


# ══════════════════════════════════════════════════════════════════
# Route 8 — Add teacher
# same pattern as Route 3
# ══════════════════════════════════════════════════════════════════

@app.route("/teachers/add", methods=["GET", "POST"])
def add_teacher():
    if request.method == "GET":
        return render_template("teachers/add.html")

    name               = request.form["name"]
    age_str            = request.form["age"]
    email              = request.form["email"]
    subject            = request.form["subject"]
    years_exp_str      = request.form["years_experience"]

    try:
        age              = validate_age(age_str)
        years_experience = int(years_exp_str)
        if years_experience < 0:
            raise ValueError("Years of experience cannot be negative.")
    except ValueError as e:
        flash(str(e), "error")
        return redirect(url_for("add_teacher"))

    db.add_teacher(name, age, email, subject, years_experience)
    flash(f"Teacher '{name}' added successfully!", "success")
    return redirect(url_for("list_teachers"))


# ══════════════════════════════════════════════════════════════════
# Route 9 — Grade calculator
# ex15 (list) + ex19 (for loop) + ex21 (functions) + ex22 (try/except)
# ══════════════════════════════════════════════════════════════════

@app.route("/grade-calculator", methods=["GET", "POST"])
def grade_calculator():
    result = None

    if request.method == "POST":
        scores_input = request.form["scores"]       # e.g. "85, 90, 78"

        try:
            raw_list   = scores_input.split(",")    # ex15 — split into list
            score_list = []
            for s in raw_list:                      # ex19 — for loop
                score_list.append(float(s.strip())) # ex07 — type conversion

            result = summarize_scores(score_list)   # ex21 — function call

        except ValueError:
            flash("Please enter valid numbers separated by commas.", "error")

    return render_template("grade_calculator.html", result=result)


# ══════════════════════════════════════════════════════════════════
# Route 10 — Class roster
# ex18 (dict) + ex19 (for loop with .items())
# ══════════════════════════════════════════════════════════════════

@app.route("/roster")
def roster():
    roster = db.get_roster()                        # returns dict[str, list[str]]
    return render_template("roster.html", roster=roster)


# ══════════════════════════════════════════════════════════════════
# Run
# ══════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    app.run(debug=True)
