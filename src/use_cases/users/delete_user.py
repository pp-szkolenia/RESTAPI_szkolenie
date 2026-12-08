import logging
from data import tasks, users
from use_cases.users._shared import get_user_or_raise


logger = logging.getLogger(__name__)


async def delete_user(user_id: int) -> None:
    user: dict = await get_user_or_raise(user_id)

    users.remove(user)
    for task in [task for task in tasks if task["owner_id"] == user_id]:
        tasks.remove(task)

    logger.debug(f"User deleted: {user_id}")
