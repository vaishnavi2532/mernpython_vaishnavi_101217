from fastapi import APIRouter
from fastapi import Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from utils import success, error
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv

import os
import jwt

load_dotenv()
router = APIRouter()

class User(BaseModel):
    name: str    
    email: str    
    role: str

class SignIn(BaseModel):
    email: str    
    password: str

class NewUser(User):
    password: str

#SignIn 
@router.post("/signin")
def signin(body: SignIn, request: Request):
    db = request.state.db
    with db.cursor(dictionary=True) as cursor:
        sql = "SELECT * FROM users WHERE email = %s"
        cursor.execute(sql, (body.email,))
        user = cursor.fetchone()
    if not user or user["passwd"] != body.password:
        return JSONResponse(
            status_code=401,
            content=error("Invalid email or password")
        )
    return success(user)