from fastapi import APIRouter, HTTPException
from schemas import UserCreate, UserLogin
from database import users_collection
from pwdlib import PasswordHash
from jose import jwt
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta


load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


password_hash = PasswordHash.recommended()


# =========================
# REGISTER
# =========================

@router.post("/register")
def register_user(user: UserCreate):

    # Check if email already exists
    existing_user = users_collection.find_one({
        "email": user.email
    })

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    # Hash password
    hashed_password = password_hash.hash(user.password)

    # Create user
    new_user = {
        "name": user.name,
        "email": user.email,
        "password": hashed_password
    }

    # Insert user into MongoDB
    result = users_collection.insert_one(new_user)

    return {
        "message": "User registered successfully",
        "user_id": str(result.inserted_id)
    }


# =========================
# LOGIN
# =========================

@router.post("/login")
def login_user(user: UserLogin):

    # Find user by email
    existing_user = users_collection.find_one({
        "email": user.email
    })

    if not existing_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    # Verify password
    if not password_hash.verify(
        user.password,
        existing_user["password"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    # Token expiry
    expire = datetime.utcnow() + timedelta(hours=1)

    # Create JWT token
    token = jwt.encode(
        {
            "user_id": str(existing_user["_id"]),
            "exp": expire
        },
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return {
        "message": "Login successful",
        "access_token": token,
        "token_type": "bearer"
    }
