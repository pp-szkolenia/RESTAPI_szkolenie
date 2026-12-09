from core.security import hash_password
from db.db_connector import DBConnector
from db.models import User
from models import UserCreate


async def create_user(connector: DBConnector, payload: UserCreate) -> User:
    data: dict = payload.model_dump()
    data["password"] = await hash_password(payload.password)

    user: User = await connector.insert(User(**data))

    return user
