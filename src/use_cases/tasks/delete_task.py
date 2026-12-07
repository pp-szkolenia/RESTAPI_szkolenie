from data import tasks
from use_cases.tasks._shared import get_task_or_raise


async def delete_task(task_id: int) -> None:
    task: dict = await get_task_or_raise(task_id)

    tasks.remove(task)
