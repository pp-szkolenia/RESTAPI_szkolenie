from fastapi import HTTPException, status
from db.db_connector import DBConnector
from db.models import User


ENTITY_NAME: str = "User"


async def get_user_or_raise(connector: DBConnector, user_id: int) -> User:
    user: User | None = await connector.get_by_id(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{ENTITY_NAME} with id '{user_id}' does not exist",
        )

    return user
