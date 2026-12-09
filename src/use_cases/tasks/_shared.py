from fastapi import HTTPException, status

from db.db_connector import DBConnector
from db.models import Task

ENTITY_NAME: str = "Task"


async def get_task_or_raise(connector: DBConnector, task_id: int) -> Task:
    task: Task | None = await connector.get_by_id(Task, task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{ENTITY_NAME} with id '{task_id}' does not exist",
        )
    return task
