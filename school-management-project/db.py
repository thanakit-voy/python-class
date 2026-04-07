# db.py — Database layer (PRE-WRITTEN — do not modify)
# =====================================================
# This file handles all SQLite3 connections and queries.
# You do NOT need to write or understand SQL to complete this project.
# Simply call the functions below from app.py.

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "school.db")


def _connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row   # rows behave like dicts: row["name"]
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# ──────────────────────────────────────────────────────────────────
# Setup
# ──────────────────────────────────────────────────────────────────

def init_db():
    """Create tables and insert seed data on first run."""
    conn = _connect()
    cur = conn.cursor()

    cur.executescript("""
        CREATE TABLE IF NOT EXISTS students (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT    NOT NULL,
            age         INTEGER NOT NULL,
            email       TEXT    NOT NULL,
            grade_level INTEGER NOT NULL,
            gpa         REAL    NOT NULL DEFAULT 0.0,
            created_at  TEXT    NOT NULL DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS teachers (
            id               INTEGER PRIMARY KEY AUTOINCREMENT,
            name             TEXT    NOT NULL,
            age              INTEGER NOT NULL,
            email            TEXT    NOT NULL,
            subject          TEXT    NOT NULL,
            years_experience INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS enrollments (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
            subject    TEXT    NOT NULL
        );
    """)

    # Seed only if tables are empty
    if cur.execute("SELECT COUNT(*) FROM students").fetchone()[0] == 0:
        students = [
            ("Alice Wong",   16, "alice.wong@school.edu",   10, 3.85),
            ("Bob Kim",      17, "bob.kim@school.edu",      11, 3.20),
            ("Carlos Ruiz",  15, "carlos.ruiz@school.edu",  9,  2.75),
            ("Diana Ross",   16, "diana.ross@school.edu",   10, 3.60),
            ("Eva Green",    18, "eva.green@school.edu",    12, 3.95),
        ]
        cur.executemany(
            "INSERT INTO students (name, age, email, grade_level, gpa) VALUES (?,?,?,?,?)",
            students
        )

    if cur.execute("SELECT COUNT(*) FROM teachers").fetchone()[0] == 0:
        teachers = [
            ("Mr. John Smith",   45, "john.smith@school.edu",   "Mathematics",        20),
            ("Ms. Sara Lee",     32, "sara.lee@school.edu",     "English",            7),
            ("Dr. Mike Johnson", 28, "mike.johnson@school.edu", "Science",            2),
        ]
        cur.executemany(
            "INSERT INTO teachers (name, age, email, subject, years_experience) VALUES (?,?,?,?,?)",
            teachers
        )

    if cur.execute("SELECT COUNT(*) FROM enrollments").fetchone()[0] == 0:
        enrollments = [
            (1, "Mathematics"), (1, "English"), (1, "Science"),
            (2, "Mathematics"), (2, "History"),
            (3, "English"),     (3, "Science"),
            (4, "Mathematics"), (4, "English"), (4, "History"),
            (5, "Mathematics"), (5, "Science"),
        ]
        cur.executemany(
            "INSERT INTO enrollments (student_id, subject) VALUES (?,?)",
            enrollments
        )

    conn.commit()
    conn.close()


# ──────────────────────────────────────────────────────────────────
# Students
# ──────────────────────────────────────────────────────────────────

def get_all_students():
    """Return a list of all students as dicts."""
    conn = _connect()
    rows = conn.execute(
        "SELECT * FROM students ORDER BY name"
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_student_by_id(student_id):
    """Return one student dict, or None if not found."""
    conn = _connect()
    row = conn.execute(
        "SELECT * FROM students WHERE id = ?", (student_id,)
    ).fetchone()
    conn.close()
    return dict(row) if row else None


def add_student(name, age, email, grade_level, gpa):
    """Insert a new student. Returns the new row id."""
    conn = _connect()
    cur = conn.execute(
        "INSERT INTO students (name, age, email, grade_level, gpa) VALUES (?,?,?,?,?)",
        (name, age, email, grade_level, gpa)
    )
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return new_id


def update_student_gpa(student_id, new_gpa):
    """Update a student's GPA. Returns True on success."""
    conn = _connect()
    conn.execute(
        "UPDATE students SET gpa = ? WHERE id = ?", (new_gpa, student_id)
    )
    conn.commit()
    conn.close()
    return True


def delete_student(student_id):
    """Delete a student and their enrollments. Returns True on success."""
    conn = _connect()
    conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()
    return True


def get_student_subjects(student_id):
    """Return a list of subject names the student is enrolled in."""
    conn = _connect()
    rows = conn.execute(
        "SELECT subject FROM enrollments WHERE student_id = ? ORDER BY subject",
        (student_id,)
    ).fetchall()
    conn.close()
    return [row["subject"] for row in rows]


# ──────────────────────────────────────────────────────────────────
# Teachers
# ──────────────────────────────────────────────────────────────────

def get_all_teachers():
    """Return a list of all teachers as dicts."""
    conn = _connect()
    rows = conn.execute(
        "SELECT * FROM teachers ORDER BY name"
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_teacher_by_id(teacher_id):
    """Return one teacher dict, or None if not found."""
    conn = _connect()
    row = conn.execute(
        "SELECT * FROM teachers WHERE id = ?", (teacher_id,)
    ).fetchone()
    conn.close()
    return dict(row) if row else None


def add_teacher(name, age, email, subject, years_experience):
    """Insert a new teacher. Returns the new row id."""
    conn = _connect()
    cur = conn.execute(
        "INSERT INTO teachers (name, age, email, subject, years_experience) VALUES (?,?,?,?,?)",
        (name, age, email, subject, years_experience)
    )
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    return new_id


# ──────────────────────────────────────────────────────────────────
# Dashboard & Roster
# ──────────────────────────────────────────────────────────────────

def get_stats():
    """Return a dict of dashboard statistics."""
    conn = _connect()
    total_students = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    total_teachers = conn.execute("SELECT COUNT(*) FROM teachers").fetchone()[0]
    avg_row = conn.execute("SELECT AVG(gpa) FROM students").fetchone()[0]
    average_gpa = round(avg_row, 2) if avg_row else 0.0
    honor_roll_count = conn.execute(
        "SELECT COUNT(*) FROM students WHERE gpa >= 3.5"
    ).fetchone()[0]
    conn.close()
    return {
        "total_students":  total_students,
        "total_teachers":  total_teachers,
        "average_gpa":     average_gpa,
        "honor_roll_count": honor_roll_count,
    }


def get_roster():
    """Return a dict mapping subject -> list of student names."""
    conn = _connect()
    rows = conn.execute("""
        SELECT e.subject, s.name
        FROM enrollments e
        JOIN students s ON s.id = e.student_id
        ORDER BY e.subject, s.name
    """).fetchall()
    conn.close()

    roster = {}
    for row in rows:
        subject = row["subject"]
        if subject not in roster:
            roster[subject] = []
        roster[subject].append(row["name"])
    return roster


# ──────────────────────────────────────────────────────────────────
# Auto-initialise on import
# ──────────────────────────────────────────────────────────────────
init_db()
