from models import UserPatch
from use_cases.users._shared import get_user_or_raise
from db.db_connector import DBConnector
from db.models import User


async def patch_user(connector: DBConnector, user_id: int, payload: UserPatch) -> tuple[User, list[str]]:
    updates: dict = payload.model_dump(exclude_unset=True)
    user: User = await get_user_or_raise(connector, user_id)
    updated: User = await connector.update(user, **updates)
    return updated, list(updates)
