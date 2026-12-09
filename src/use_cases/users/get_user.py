from core.security import ensure_admin
from db.db_connector import DBConnector
from db.models import User
from models import TokenData
from use_cases.users._shared import get_user_or_raise


async def get_user(connector: DBConnector, user_id: int, actor: TokenData) -> User:
    ensure_admin(actor)
    return await get_user_or_raise(connector, user_id)
