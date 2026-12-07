from datetime import datetime
from fastapi import APIRouter, status

from data import users
from models.users.requests import UserCreate


router = APIRouter(tags=["users"])

PUBLIC_FIELDS = ("user_id", "username", "email", "is_admin", "created_at")


@router.get("/users", description="Get all users")
async def get_users() -> dict:
    return {
        "count": len(users),
        "results": [{field: user[field]
                     for field in PUBLIC_FIELDS}
                    for user in users]
    }


@router.post("/users", description="Add a new user", status_code=status.HTTP_201_CREATED)
async def create_user(payload: UserCreate) -> dict:
    new_user: dict = {
        "user_id": max(user["user_id"] for user in users) + 1,
        **payload.model_dump(),
        "created_at": datetime.now()
    }

    users.append(new_user)
    return {
        "message": "New user added",
        "details": {field: new_user[field] for field in new_user if field in PUBLIC_FIELDS}
    }
