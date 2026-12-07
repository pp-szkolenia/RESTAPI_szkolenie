from datetime import datetime

from data import tasks
from models import TaskCreate
from use_cases.tasks._shared import next_task_id


async def create_task(payload: TaskCreate) -> dict:
    new_task: dict = {
        "task_id": next_task_id(),
        **payload.model_dump(),
        "created_at": datetime.now()
    }
    tasks.append(new_task)

    return new_task
