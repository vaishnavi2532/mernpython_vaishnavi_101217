from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connection

app = FastAPI()

class User(BaseModel):
    name: str
    email: str
    role: str


@app.get("/users")
def get_users():

    connection = get_connection()

    cursor = connection.cursor(dictionary=True)

    cursor.execute("select * from users")

    users = cursor.fetchall()

    cursor.close()
    connection.close()

    return users