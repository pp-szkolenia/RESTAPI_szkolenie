from models import UserReplace
from db.db_connector import DBConnector
from db.models import User
from use_cases.users._shared import get_user_or_raise
from core.security import hash_password


async def replace_user(connector: DBConnector, user_id: int, payload: UserReplace) -> User:
    user: User = await get_user_or_raise(connector, user_id)
    data: dict = payload.model_dump()
    data["password"] = await hash_password(data["password"])

    updated: User = await connector.update(user, **data)
    return updated
