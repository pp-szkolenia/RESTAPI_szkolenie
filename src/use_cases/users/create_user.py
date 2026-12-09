
from db.db_connector import DBConnector
from db.models import User
from models import UserCreate


async def create_user(connector: DBConnector, payload: UserCreate) -> User:
    user: User = await connector.insert(
        User(**payload.model_dump())
    )

    return user
