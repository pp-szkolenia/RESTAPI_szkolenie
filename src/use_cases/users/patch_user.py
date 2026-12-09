from models import TokenData, UserPatch
from use_cases.users._shared import get_user_or_raise
from db.db_connector import DBConnector
from db.models import User
from core.security import ensure_admin, ensure_owner_or_admin, hash_password


async def patch_user(connector: DBConnector, user_id: int, payload: UserPatch, actor: TokenData) -> tuple[User, list[str]]:
    updates: dict = payload.model_dump(exclude_unset=True)
    if "password" in updates:
        updates["password"] = await hash_password(updates["password"])

    user: User = await get_user_or_raise(connector, user_id)
    ensure_owner_or_admin(actor, user.user_id)
    if "is_admin" in updates and updates["is_admin"] != user.is_admin:
        ensure_admin(actor)

    updated: User = await connector.update(user, **updates)
    return updated, list(updates)
