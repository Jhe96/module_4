from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    """Schema for user registration."""
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=100)


class UserLogin(BaseModel):
    """Schema for user login."""
    email_or_username: str
    password: str


class UserResponse(BaseModel):
    """Schema for user response (excludes hashed_password)."""
    id: int
    username: str
    email: str
    created_at: datetime
    updated_at: datetime | None

    class Config:
        from_attributes = True
