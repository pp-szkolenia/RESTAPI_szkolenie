from datetime import datetime
from fastapi import APIRouter, status, HTTPException

from data import users
from models import UserCreate


router = APIRouter(tags=["users"], prefix="/users")

PUBLIC_FIELDS = ("user_id", "username", "email", "is_admin", "created_at")


@router.get("", description="Get all users")
async def get_users() -> dict:
    return {
        "count": len(users),
        "results": [{field: user[field]
                     for field in PUBLIC_FIELDS}
                    for user in users]
    }


@router.get("/{user_id}", description="Get a single user")
async def get_user(user_id: int) -> dict:
    for user in users:
        if user["user_id"] == user_id:
            return {
                "result": {
                    field: user[field] for field in PUBLIC_FIELDS
                }
            }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"User with id {user_id} does not exist"
    )


@router.post("", description="Add a new user", status_code=status.HTTP_201_CREATED)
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


@router.post(
    "/bulk", status_code=status.HTTP_201_CREATED,
    description="Add many users in a single request"
)
async def create_users_bulk(payload: list[UserCreate]) -> dict:
    new_users: list[dict] = []
    next_id: int = max(user["user_id"] for user in users) + 1

    for index, item in enumerate(payload):
        new_users.append(
            {
                "user_id": next_id + index,
                **item.model_dump(),
                "created_at": datetime.now()
            }
        )
    users.extend(new_users)
    return {
        "message": f"{len(new_users)} new users added",
        "count": len(new_users),
        "details": [{field: user[field]
                     for field in PUBLIC_FIELDS}
                    for user in new_users]
    }
