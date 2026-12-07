from datetime import datetime

from data import tasks
from models import TaskCreate
from use_cases.tasks._shared import next_task_id


async def create_tasks_bulk(payloads: list[TaskCreate]) -> list[dict]:
    new_tasks: list[dict] = []
    next_id: int = next_task_id()

    for index, payload in enumerate(payloads):
        new_tasks.append(
            {
                "task_id": next_id + index,
                **payload.model_dump(),
                "created_at": datetime.now(),
            }
        )

    tasks.extend(new_tasks)

    return new_tasks
