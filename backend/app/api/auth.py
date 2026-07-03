from fastapi import APIRouter
from pydantic import BaseModel, EmailStr

router = APIRouter(prefix="/auth", tags=["Auth"])

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

@router.post("/login")
def login(payload: LoginRequest):
    demo_users = {
        "admin@voltwatch.com": {"password": "Admin@123", "name": "Admin User", "role": "admin"},
        "ops@voltwatch.com": {"password": "Ops@12345", "name": "Ops User", "role": "ops"},
        "viewer@voltwatch.com": {"password": "View@12345", "name": "Viewer User", "role": "viewer"},
    }

    user = demo_users.get(payload.email)
    if not user or user["password"] != payload.password:
        return {"detail": "Invalid credentials"}

    return {
        "access_token": "demo-token",
        "token_type": "bearer",
        "user": {"name": user["name"], "email": payload.email, "role": user["role"]},
    }