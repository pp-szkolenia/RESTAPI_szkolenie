from use_cases.users._shared import get_user_or_raise


async def get_user(user_id: int) -> dict:
    return await get_user_or_raise(user_id)
