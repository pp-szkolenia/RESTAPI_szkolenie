from fastapi import HTTPException, status

from data import tasks

ENTITY_NAME: str = "Task"


async def get_task_or_raise(task_id: int) -> dict:
    for task in tasks:
        if task["task_id"] == task_id:
            return task

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"{ENTITY_NAME} with id '{task_id}' does not exist"
    )


def next_task_id() -> int:
    return max(task["task_id"] for task in tasks) + 1
