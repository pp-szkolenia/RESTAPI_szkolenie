import logging

from fastapi import HTTPException, status

from core.security import create_access_token, verify_password
from db.db_connector import DBConnector
from db.models import User
from models import LoginRequest

logger: logging.Logger = logging.getLogger(__name__)


async def login(connector: DBConnector, credentials: LoginRequest) -> str:
    users: list[User] = await connector.get_many(
        User, User.username == credentials.username, limit=1
    )

    if not users or not await verify_password(credentials.password, users[0].password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials"
        )

    logger.debug(f"User logged in: {users[0].user_id}")
    return create_access_token(
        {"user_id": users[0].user_id, "is_admin": users[0].is_admin}
    )
