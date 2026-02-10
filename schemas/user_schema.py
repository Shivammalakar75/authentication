# schemas/user_schema.py
from pydantic import BaseModel, Field

class SignupSchema(BaseModel):
    username: str = Field(min_length=3)
    password: str = Field(min_length=6)

class LoginSchema(BaseModel):
    username: str
    password: str
    
class UserResponse(BaseModel):
    id: int
    username: str
