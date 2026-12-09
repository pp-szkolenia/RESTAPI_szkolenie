from models import TokenData, UserReplace
from db.db_connector import DBConnector
from db.models import User
from use_cases.users._shared import get_user_or_raise
from core.security import ensure_admin, ensure_owner_or_admin, hash_password


async def replace_user(connector: DBConnector, user_id: int, payload: UserReplace, actor: TokenData) -> User:
    user: User = await get_user_or_raise(connector, user_id)
    ensure_owner_or_admin(actor, user.user_id)
    if payload.is_admin != user.is_admin:
        ensure_admin(actor)

    data: dict = payload.model_dump()
    data["password"] = await hash_password(data["password"])

    updated: User = await connector.update(user, **data)
    return updated
