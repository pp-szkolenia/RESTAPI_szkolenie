from db.db_connector import DBConnector
from db.models import User
from models import UserCreate
from core.security import hash_password


async def create_users_bulk(connector: DBConnector, payloads: list[UserCreate]) -> list[User]:
    users: list[User] = []
    for payload in payloads:
        data: dict = payload.model_dump()
        data["password"] = await hash_password(payload.password)
        users.append(User(**data))

    created_users: list[User] = await connector.insert_many(users)
    return created_users
