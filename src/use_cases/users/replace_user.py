from models import UserReplace
from use_cases.users._shared import get_user_or_raise


async def replace_user(user_id: int, payload: UserReplace) -> dict:
    user: dict = await get_user_or_raise(user_id)

    user.update(payload.model_dump())

    return user
