import logging
from data import tasks, users
from use_cases.users._shared import get_user_or_raise
from db.db_connector import DBConnector
from db.models import User
from models import TokenData
from core.security import ensure_owner_or_admin


logger = logging.getLogger(__name__)


async def delete_user(connector: DBConnector, user_id: int, actor: TokenData) -> None:
    user: User = await get_user_or_raise(connector, user_id)
    ensure_owner_or_admin(actor, user.user_id)
    await connector.delete(user)

    logger.debug(f"User deleted: {user_id}")
