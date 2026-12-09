from core.security import ensure_admin
from db.db_connector import DBConnector
from db.models import User
from models import TokenData, UserFilters
from use_cases.users._shared import build_user_conditions


async def list_users(connector: DBConnector, filters: UserFilters, actor: TokenData) -> list[User]:
    ensure_admin(actor)

    conditions = build_user_conditions(filters)
    users: list[User] = await connector.get_many(User, *conditions, order_by=[User.user_id])
    return users
