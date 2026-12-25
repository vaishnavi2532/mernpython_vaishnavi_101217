from fastapi import FastAPI

app = FastAPI()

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