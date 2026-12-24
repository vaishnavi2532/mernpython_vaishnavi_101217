from fastapi import FastAPI

app = FastAPI();

courses = [
     {"id": 1, "name": "Python"},
    {"id": 2, "name": "ReactJS"},
    {"id": 3, "name": "MySQL"}]

@app.get("/")
def home():
    return {"message" : "sunbeam coures management system"}

@app.get("/courses")
def get_couress():
    return courses
