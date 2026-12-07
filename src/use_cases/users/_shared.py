from fastapi import HTTPException, status

from data import users

ENTITY_NAME: str = "User"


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
