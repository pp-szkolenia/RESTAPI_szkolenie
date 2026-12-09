from models import UserReplace
from db.db_connector import DBConnector
from db.models import User
from use_cases.users._shared import get_user_or_raise


async def replace_user(connector: DBConnector, user_id: int, payload: UserReplace) -> User:
    user: User = await get_user_or_raise(connector, user_id)
    updated: User = await connector.update(user, **payload.model_dump())
    return updated
