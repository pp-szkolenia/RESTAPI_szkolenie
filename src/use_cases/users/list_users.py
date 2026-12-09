from db.db_connector import DBConnector
from db.models import User


async def list_users(connector: DBConnector) -> list[User]:
    users: list[User] = await connector.get_many(User, order_by=[User.user_id])
    return users
