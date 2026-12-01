#for req and resp
from pydantic import BaseModel, EmailStr, Field

class UserCreation(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=4)