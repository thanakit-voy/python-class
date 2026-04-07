# app.py — Flask Application (STUDENT TASK)
# ==========================================
# This file is the main backend of the School Management System.
# The frontend (HTML/CSS) and database layer (db.py) are already done.
#
# YOUR JOB: Fill in every block marked with TODO.
# Each TODO tells you:
#   - Which exercise to look at for the concept
#   - What exact steps to follow
#
# How to run:
#   pip install flask
#   python app.py
#   Open http://127.0.0.1:5000 in your browser
#
# Recommended completion order:
#   utils.py first → then routes 1→11 top to bottom

from flask import Flask, render_template, request, redirect, url_for, flash, abort
import db
from models import Student, Teacher
from utils import (
    validate_gpa, validate_age, generate_email,
    get_letter_grade, calculate_average, summarize_scores,
    format_student_id,
)

app = Flask(__name__)
app.secret_key = "school-secret-key-2024"   # required for flash messages


# ── Reverse-proxy support ─────────────────────────────────────────────────────
# If your app runs behind a proxy with a URL prefix (e.g. /proxy/5000/),
# set PROXY_PREFIX below.
# Leave it as "" for normal local development at localhost:5000.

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
# Route 0 — Dashboard  (PRE-WRITTEN: study this as a model)
# ══════════════════════════════════════════════════════════════════

@app.route("/")
def index():
    """Home page — shows school statistics.

    This route is FULLY WRITTEN for you.
    Read it carefully — every other route follows the same pattern:
      1. Get data from db
      2. Pass data to render_template()
    """
    stats = db.get_stats()
    # stats is a dict:
    # {
    #   "total_students":  5,
    #   "total_teachers":  3,
    #   "average_gpa":     3.47,
    #   "honor_roll_count": 3
    # }
    return render_template("index.html", stats=stats)


# ══════════════════════════════════════════════════════════════════
# Route 1 — List all students  (GET /students)
# ══════════════════════════════════════════════════════════════════

@app.route("/students")
def list_students():
    """Show a table of all students.

    TODO — Exercise 15 (list) + Exercise 19 (for loop)
    ---------------------------------------------------
    Step 1: Call db.get_all_students().
            It returns a list of dicts, like:
            [
              {"id": 1, "name": "Alice Wong", "gpa": 3.85, ...},
              {"id": 2, "name": "Bob Kim",    "gpa": 3.20, ...},
            ]
            Store the result in a variable called `students`.

    Step 2: Pass the list to the template:
              return render_template("students/list.html", students=students)

    That's it! The template uses a for loop (like ex19.py) to display each row.

    Hint: Look at Route 0 above — this route follows the exact same pattern.
    """
    # TODO: replace the two lines below
    students = None
    return render_template("students/list.html", students=students)


# ══════════════════════════════════════════════════════════════════
# Route 2 — View student profile  (GET /students/<id>)
# ══════════════════════════════════════════════════════════════════

@app.route("/students/<int:student_id>")
def student_profile(student_id):
    """Show one student's full profile page.

    TODO — Exercise 18 (dict) + Exercise 23/24 (class)
    ---------------------------------------------------
    Step 1: Call db.get_student_by_id(student_id).
            Store the result in a variable called `row`.
            If `row` is None, the student doesn't exist — call abort(404).
            (abort(404) tells Flask to show a "Not Found" page automatically.)

    Step 2: Build a Student object from the dict:
              student = Student(
                  name=row["name"],
                  age=row["age"],
                  email=row["email"],
                  student_id=row["id"],
                  grade_level=row["grade_level"],
                  gpa=row["gpa"],
              )

    Step 3: Get the student's enrolled subjects:
              subjects = db.get_student_subjects(student_id)
            (returns a list of strings like ["English", "Mathematics"])

    Step 4: Return the rendered template:
              return render_template("students/profile.html",
                                     student=student, subjects=subjects)

    Hint: In ex18.py you accessed dictionary values with row["key"].
    Hint: Student objects have useful methods: student.format_id(),
          student.get_letter_grade(), student.is_honor_roll().
          The template uses these — you do not need to call them yourself.
    """
    # TODO: write your code here
    pass


# ══════════════════════════════════════════════════════════════════
# Route 3 — Add student form  (GET + POST /students/add)
# ══════════════════════════════════════════════════════════════════

@app.route("/students/add", methods=["GET", "POST"])
def add_student():
    """Show the add-student form (GET) and process it (POST).

    The GET branch is already done. Fill in the POST branch below.

    TODO (POST) — Exercise 07 (type conversion) + Exercise 22 (try/except)
    -----------------------------------------------------------------------
    Step 1: Read the five form fields using request.form["field_name"].
            The field names are: "name", "age", "email", "grade_level", "gpa"
            Store each in its own variable.
            Note: all values from the form arrive as STRINGS.

    Step 2: Wrap steps 3–5 in a try/except ValueError block.
            If a ValueError is raised, run:
              flash(str(e), "error")
              return redirect(url_for("add_student"))

    Step 3: Convert the numeric fields using validate_age() and validate_gpa()
            from utils.py (which you already wrote):
              age         = validate_age(age_str)
              grade_level = int(grade_level_str)   ← simple conversion
              gpa         = validate_gpa(gpa_str)

    Step 4: Save to the database:
              db.add_student(name, age, email, grade_level, gpa)

    Step 5: Show a success message and redirect to the student list:
              flash("Student added successfully!", "success")
              return redirect(url_for("list_students"))

    Hint: In ex07.py you used int() and float() to convert strings.
    Hint: In ex22.py Part A you wrapped risky code in try/except.
    Hint: request.form["name"] is the same idea as input() — both give you a string.
    """
    if request.method == "GET":
        return render_template("students/add.html")

    # TODO: write the POST logic here
    pass


# ══════════════════════════════════════════════════════════════════
# Route 4 — Update student GPA  (POST /students/<id>/update-gpa)
# ══════════════════════════════════════════════════════════════════

@app.route("/students/<int:student_id>/update-gpa", methods=["POST"])
def update_gpa(student_id):
    """Update a student's GPA from the profile page form.

    TODO — Exercise 13 (augmented assignment concept) + Exercise 22 (try/except)
    -----------------------------------------------------------------------------
    Step 1: Get the new GPA string from the form:
              gpa_str = request.form["gpa"]

    Step 2: Wrap in try/except ValueError:
              On error → flash(str(e), "error") and redirect to
              url_for("student_profile", student_id=student_id)

    Step 3: Convert using validate_gpa(gpa_str) from utils.py.

    Step 4: Save to the database:
              db.update_student_gpa(student_id, new_gpa)

    Step 5: Success message and redirect back to the student's profile:
              flash("GPA updated successfully!", "success")
              return redirect(url_for("student_profile", student_id=student_id))

    Hint: In ex13.py you modified a gpa variable with gpa *= 1.05.
          Here you are replacing it entirely — same idea, just direct assignment.
    Hint: The validation rule (0.0–4.0) is the same as ex22.py Part C set_gpa().
    """
    # TODO: write your code here
    pass


# ══════════════════════════════════════════════════════════════════
# Route 5 — Delete student  (POST /students/<id>/delete)
# ══════════════════════════════════════════════════════════════════

@app.route("/students/<int:student_id>/delete", methods=["POST"])
def delete_student(student_id):
    """Delete a student from the system.

    TODO — only 3 lines needed!
    ---------------------------
    Step 1: Call db.delete_student(student_id).
    Step 2: flash("Student deleted.", "success")
    Step 3: return redirect(url_for("list_students"))

    Hint: This is the shortest route. No try/except needed here.
    """
    # TODO: write your code here
    pass


# ══════════════════════════════════════════════════════════════════
# Route 6 — List all teachers  (GET /teachers)
# ══════════════════════════════════════════════════════════════════

@app.route("/teachers")
def list_teachers():
    """Show a table of all teachers.

    TODO — same pattern as list_students (Route 1)
    -----------------------------------------------
    Step 1: Call db.get_all_teachers(). Store result in `teachers`.
    Step 2: return render_template("teachers/list.html", teachers=teachers)

    Hint: This is almost identical to Route 1. You already know how to do this!
    """
    # TODO: write your code here
    pass


# ══════════════════════════════════════════════════════════════════
# Route 7 — View teacher profile  (GET /teachers/<id>)
# ══════════════════════════════════════════════════════════════════

@app.route("/teachers/<int:teacher_id>")
def teacher_profile(teacher_id):
    """Show one teacher's profile page.

    TODO — same pattern as student_profile (Route 2)
    -------------------------------------------------
    Step 1: Call db.get_teacher_by_id(teacher_id).
            If None → abort(404).

    Step 2: Build a Teacher object:
              teacher = Teacher(
                  name=row["name"],
                  age=row["age"],
                  email=row["email"],
                  teacher_id=row["id"],
                  subject=row["subject"],
                  years_experience=row["years_experience"],
              )

    Step 3: return render_template("teachers/profile.html", teacher=teacher)

    Hint: teacher.get_seniority() returns "Junior" / "Senior" / "Veteran"
          — the same logic you wrote in ex24.py.
    Hint: teacher.format_id() returns "TCH-0001".
    """
    # TODO: write your code here
    pass


# ══════════════════════════════════════════════════════════════════
# Route 8 — Add teacher  (GET + POST /teachers/add)
# ══════════════════════════════════════════════════════════════════

@app.route("/teachers/add", methods=["GET", "POST"])
def add_teacher():
    """Show the add-teacher form (GET) and process it (POST).

    TODO (POST) — same pattern as add_student (Route 3)
    ----------------------------------------------------
    Form fields: "name", "age", "email", "subject", "years_experience"

    Step 1: Read all five fields from request.form.
    Step 2: Wrap in try/except ValueError.
    Step 3: Convert: age = validate_age(age_str)
                     years_experience = int(years_experience_str)
                     (No GPA here — teachers don't have one)
    Step 4: Call db.add_teacher(name, age, email, subject, years_experience).
    Step 5: flash("Teacher added successfully!", "success")
            return redirect(url_for("list_teachers"))

    Hint: Identical pattern to Route 3 — reuse what you wrote there.
    """
    if request.method == "GET":
        return render_template("teachers/add.html")

    # TODO: write the POST logic here
    pass


# ══════════════════════════════════════════════════════════════════
# Route 9 — Grade Calculator  (GET + POST /grade-calculator)
# ══════════════════════════════════════════════════════════════════

@app.route("/grade-calculator", methods=["GET", "POST"])
def grade_calculator():
    """Accept a comma-separated list of scores and show the summary.

    TODO (POST) — Exercise 15 (list) + Exercise 19 (for loop)
                  + Exercise 21 (functions) + Exercise 22 (try/except)
    ------------------------------------------------------------------
    Step 1: Get the scores input string from the form:
              scores_input = request.form["scores"]
            It looks like: "85, 90, 78, 92"

    Step 2: Split it into a list of strings using .split(",").
            Hint: "85,90,78".split(",") → ["85", "90", "78"]

    Step 3: Wrap steps 4–5 in try/except ValueError.
            On error: flash("Please enter valid numbers separated by commas.", "error")

    Step 4: Convert each string to a float.
            Use a for loop to build a new list called score_list:
              score_list = []
              for s in raw_list:
                  score_list.append(float(s.strip()))
            Hint: In ex07.py you used float() to convert strings.
            Hint: .strip() removes accidental spaces around the number.

    Step 5: Call summarize_scores(score_list) from utils.py.
            Store the returned dict in `result`.

    The result dict will be passed to the template automatically below.

    Hint: summarize_scores() returns:
          {"average": 87.5, "grade": "B", "highest": 92, "lowest": 78}
    """
    result = None   # stays None on GET or if an error occurs

    if request.method == "POST":
        # TODO: write the POST logic here
        pass

    return render_template("grade_calculator.html", result=result)


# ══════════════════════════════════════════════════════════════════
# Route 10 — Class Roster  (GET /roster)
# ══════════════════════════════════════════════════════════════════

@app.route("/roster")
def roster():
    """Show which students are in each subject.

    TODO — Exercise 18 (dict) + Exercise 19 (for loop with .items())
    ----------------------------------------------------------------
    Step 1: Call db.get_roster().
            It returns a dict like:
            {
              "English":     ["Alice Wong", "Bob Kim"],
              "Mathematics": ["Alice Wong", "Carlos Ruiz"],
              ...
            }
            Store it in a variable called `roster`.

    Step 2: return render_template("roster.html", roster=roster)

    Hint: In ex18.py you looped over a dict using .items():
            for subject, names in roster.items():
          The template does exactly this to display each class.
    """
    # TODO: write your code here
    pass


# ══════════════════════════════════════════════════════════════════
# Run the app
# ══════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    app.run(debug=True)
