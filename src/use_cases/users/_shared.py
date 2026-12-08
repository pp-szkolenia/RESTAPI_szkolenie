from fastapi import HTTPException, status

from data import users
from core.exceptions import DuplicateRecordError

ENTITY_NAME: str = "User"


async def ensure_unique(username: str | None, email: str | None, exclude_user_id: int | None = None):
    for user in users:
        if user["user_id"] == exclude_user_id:
            continue
        if user["username"] == username:
            raise DuplicateRecordError(ENTITY_NAME, "username", username)
        if user["email"] == email:
            raise DuplicateRecordError(ENTITY_NAME, "email", email)


async def get_user_or_raise(user_id: int) -> dict:
    for user in users:
        if user["user_id"] == user_id:
            return user

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"{ENTITY_NAME} with id '{user_id}' does not exist",
    )


def next_user_id() -> int:
    return max((user["user_id"] for user in users), default=0) + 1
