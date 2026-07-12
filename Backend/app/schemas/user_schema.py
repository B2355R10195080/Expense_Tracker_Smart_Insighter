from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    name: str = Field(
        min_length=2,
        max_length=100,
        description="User full name"
    )

    email: EmailStr

    password: str = Field(
        min_length=6,
        max_length=72,
        description="Password must be between 6 and 72 characters"
    )


class UserLogin(BaseModel):
    email: EmailStr
    password: str