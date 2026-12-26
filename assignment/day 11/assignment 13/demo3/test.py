from database import get_connection

db = get_connection()

print("database connected successfully!")

db.close()

