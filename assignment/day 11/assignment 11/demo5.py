from fastapi import FastAPI

app = FastAPI()

@app.get("/courses")
def get_courses():
    courses = [
        {"id": 1, "name": "Python", "duration": "1 Month"},
        {"id": 2, "name": "ReactJS", "duration": "1 Month"},
        {"id": 3, "name": "MySQL", "duration": "15 Days"},
        {"id": 4, "name": "FastAPI", "duration": "1 Month"},
        {"id": 5, "name": "MERN Stack", "duration": "3 Months"}
    ]
    return {"courses": courses}



@app.get("/faculty")
def get_faculty():
    faculty = [
        {"id": 1, "name": "Amit", "subject": "Python"},
        {"id": 2, "name": "Rahul", "subject": "ReactJS"},
        {"id": 3, "name": "Sneha", "subject": "MySQL"}
    ]
    return {"faculty": faculty}


@app.get("/schedules")
def get_schedule():
    schedules = [
        {"id": 1, "course": "Python", "time": "09:00"},
        {"id": 2, "course": "ReactJS", "time": "11:00"},
        {"id": 3, "course": "MySQL", "time": "14:00"}
    ]
    return {"schedules": schedules}


@app.get("/")
def home():
    return {"message": "Welcome to Sunbeam Course Management System"}