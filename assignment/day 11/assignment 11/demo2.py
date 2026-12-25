from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def get_message():

    return {
        "message": "Welcome to Sunbeam Course Management System"
    }