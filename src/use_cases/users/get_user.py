from db.db_connector import DBConnector
from db.models import User
from use_cases.users._shared import get_user_or_raise


async def get_user(connector: DBConnector, user_id: int) -> User:
    return await get_user_or_raise(connector, user_id)
