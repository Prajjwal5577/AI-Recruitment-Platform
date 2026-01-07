from pydantic import BaseModel, EmailStr


# -----------------------------
# REQUEST SCHEMAS
# -----------------------------
class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


# -----------------------------
# RESPONSE SCHEMA
# -----------------------------
class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: str   # ✅ ADD THIS

    class Config:
        from_attributes = True
