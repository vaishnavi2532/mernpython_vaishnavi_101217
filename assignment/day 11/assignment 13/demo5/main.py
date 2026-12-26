from fastapi import FastAPI
from database import get_connection

app = FastAPI()

@app.get("/admins")
def get_admins():

    db = get_connection()

    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users WHERE role = 'ADMIN'")

    result = cursor.fetchall()

    cursor.close()
    db.close()

    return result