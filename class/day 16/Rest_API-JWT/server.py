from fastapi import FastAPI
from fastapi import Request
from database import get_connection
from dotenv import load_dotenv
from router import books
from router import users

import os
import uvicorn

load_dotenv()
app = FastAPI()

# Database Middleware
@app.middleware("http")
async def database_middleware(request: Request, call_next):
    db = get_connection()
    print("Database connected")
    request.state.db = db
    try:
        response = await call_next(request)
        return response
    finally:
        db.close()
        print("Database connection returned to pool")

# Register Routers
app.include_router(books.router, prefix="/books")
app.include_router(users.router, prefix="/users")

# Start Server
if __name__ == "__main__":
    uvicorn.run("server:app",port=int(os.getenv("PORT", 5000)),reload=True)