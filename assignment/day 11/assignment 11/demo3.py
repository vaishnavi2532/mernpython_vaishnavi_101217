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