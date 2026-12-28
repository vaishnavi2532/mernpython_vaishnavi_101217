
from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connection

app = FastAPI()


# Pydantic Model
class Course(BaseModel):
    course_name: str
    duration: str
    fees: float
    category: str
    status: str


# Q4 - Get all courses
@app.get("/courses")
def get_courses():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses")
    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


# Q5 - Active courses
@app.get("/active-courses")
def get_active_courses():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses WHERE status = 'ACTIVE'")
    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


# Inactive courses
@app.get("/inactive-courses")
def get_inactive_courses():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses WHERE status = 'INACTIVE'")
    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


# Internship courses
@app.get("/internship-courses")
def get_internship_courses():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses WHERE category = 'INTERNSHIP'")
    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


# Affordable courses
@app.get("/affordable-courses")
def get_affordable_courses():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses WHERE fees < 10000")
    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


# Course names and duration
@app.get("/course-names")
def get_course_names():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT course_name, duration FROM courses")
    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


# Sorted courses
@app.get("/sorted-courses")
def get_sorted_courses():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses ORDER BY fees ASC")
    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result
