
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Course Management System Started"
    }

@app.get("/courses")
def get_courses():
    return {
        "courses": ["Python", "ReactJS", "MySQL"]
    }
