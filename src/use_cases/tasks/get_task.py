from use_cases.tasks._shared import get_task_or_raise


async def get_task(task_id: int) -> dict:
    return await get_task_or_raise(task_id)
