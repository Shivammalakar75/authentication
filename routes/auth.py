# app/routes/auth.py
from fastapi import APIRouter, HTTPException, status
from schemas.user_schema import SignupSchema, LoginSchema,UserResponse
from models.user_model import get_user_by_username, create_user, get_users
from core.security import hash_password, verify_password

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/signup", status_code=status.HTTP_201_CREATED)
def signup(data: SignupSchema):
    if get_user_by_username(data.username):
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    hashed_pwd = hash_password(data.password)
    create_user(data.username, hashed_pwd)

    return {"message": "User created successfully"}

@router.post("/login")
def login(data: LoginSchema):
    user = get_user_by_username(data.username)

    if not user or not verify_password(data.password, user["password"]):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    return {
        "message": "Login successful",
        "user_id": user["id"]
    }

@router.get("/user/{username}", response_model=UserResponse)
def fetch_user(username: str):
    user = get_user_by_username(username)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user

@router.get("/user",response_model=list[UserResponse])
def fetch_all_user():
    users = get_users()
    if not users:
        raise HTTPException(status_code=404, detail="users not found!")
    
    return users