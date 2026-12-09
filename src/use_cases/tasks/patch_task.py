import logging

from db.db_connector import DBConnector
from db.models import Task
from models import TaskPatch
from use_cases.tasks._shared import get_task_or_raise

logger: logging.Logger = logging.getLogger(__name__)


async def patch_task(
    connector: DBConnector, task_id: int, payload: TaskPatch
) -> tuple[Task, list[str]]:
    updates: dict = payload.model_dump(exclude_unset=True)

    task: Task = await get_task_or_raise(connector, task_id)

    updated: Task = await connector.update(task, **updates)
    logger.debug(f"Task patched: {task_id}, fields: {', '.join(updates)}")
    return updated, list(updates)
