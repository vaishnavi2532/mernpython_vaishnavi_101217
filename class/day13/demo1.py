
from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connection

app = FastAPI()


# User Model
class User(BaseModel):
    name: str
    email: str
    role: str


# GET - Retrieve all users
@app.get("/users")
def get_users():
    db = get_connection()

    try:
        cursor = db.cursor(dictionary=True)

        sql = "SELECT id, name, email, role FROM users"
        cursor.execute(sql)

        user = cursor.fetchall()

        return user

    finally:
        db.close()


# GET - Retrieve user by ID
@app.get("/users/{id}")
def get_user(id: int):
    db = get_connection()

    try:
        cursor = db.cursor(dictionary=True)

        sql = "SELECT id, name, email, role FROM users WHERE id = %s"
        cursor.execute(sql, (id,))

        user = cursor.fetchone()

        return user

    finally:
        db.close()


# POST - Add new user
@app.post("/users")
def add_users(user: User):
    db = get_connection()

    try:
        cursor = db.cursor()

        sql = "INSERT INTO users (name, email, role) VALUES (%s, %s, %s)"
        values = (user.name, user.email, user.role)

        cursor.execute(sql, values)
        db.commit()

        return {"message": "User added successfully"}

    finally:
        cursor.close()
        db.close()


# PUT - Update user
@app.put("/users/{id}")
def update_user(id: int, user: User):
    db = get_connection()

    try:
        cursor = db.cursor()

        sql = """
        UPDATE users
        SET name = %s, email = %s, role = %s
        WHERE id = %s
        """

        values = (user.name, user.email, user.role, id)

        cursor.execute(sql, values)
        db.commit()

        return {"message": "User updated successfully"}

    finally:
        cursor.close()
        db.close()


# DELETE - Delete user
@app.delete("/users/{id}")
def delete_user(id: int):
    db = get_connection()

    try:
        cursor = db.cursor()

        sql = "DELETE FROM users WHERE id = %s"
        cursor.execute(sql, (id,))

        db.commit()

        return {"message": "User deleted successfully"}

    finally:
        cursor.close()
        db.close()
