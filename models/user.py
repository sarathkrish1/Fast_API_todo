from pydantic import BaseModel, Field

class User(BaseModel):
    username: str
    password: str = Field(
        min_length=6,
        description="Password must be at least 6 characters"
    )

class LoginRequest(BaseModel):
    username: str
    password: str