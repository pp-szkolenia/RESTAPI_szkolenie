from models import UserPatch
from use_cases.users._shared import get_user_or_raise


async def patch_user(user_id: int, payload: UserPatch) -> tuple[dict, list[str]]:
    updates: dict = payload.model_dump(exclude_unset=True)

    user: dict = await get_user_or_raise(user_id)

    user.update(updates)

    return user, list(updates)
