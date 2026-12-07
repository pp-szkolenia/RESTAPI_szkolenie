from models import TaskReplace
from use_cases.tasks._shared import get_task_or_raise


async def replace_task(task_id: int, payload: TaskReplace) -> dict:
    task: dict = await get_task_or_raise(task_id)

    task.update(payload.model_dump())

    return task
