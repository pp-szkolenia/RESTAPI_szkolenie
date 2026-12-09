from db.db_connector import DBConnector
from db.models import User
from models import UserCreate


async def create_users_bulk(connector: DBConnector, payloads: list[UserCreate]) -> list[User]:
    users: list[User] = [User(**payload.model_dump()) for payload in payloads]
    created_users: list[User] = await connector.insert_many(users)
    return created_users
