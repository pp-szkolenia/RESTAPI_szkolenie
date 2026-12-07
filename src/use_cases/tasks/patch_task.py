from models import TaskPatch
from use_cases.tasks._shared import get_task_or_raise


async def patch_task(task_id: int, payload: TaskPatch) -> tuple[dict, list[str]]:
    updates: dict = payload.model_dump(exclude_unset=True)

    task: dict = await get_task_or_raise(task_id)

    task.update(updates)

    return task, list(updates)
