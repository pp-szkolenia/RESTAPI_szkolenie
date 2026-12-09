from db.db_connector import DBConnector
from db.models import User
from models import UserFilters
from use_cases.users._shared import build_user_conditions


async def list_users(connector: DBConnector, filters: UserFilters) -> list[User]:
    conditions = build_user_conditions(filters)
    users: list[User] = await connector.get_many(User, *conditions, order_by=[User.user_id])
    return users
