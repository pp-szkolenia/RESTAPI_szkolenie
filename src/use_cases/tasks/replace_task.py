import logging

from db.db_connector import DBConnector
from db.models import Task
from models import TaskReplace
from use_cases.tasks._shared import get_task_or_raise

logger: logging.Logger = logging.getLogger(__name__)


async def replace_task(
    connector: DBConnector, task_id: int, payload: TaskReplace
) -> Task:
    task: Task = await get_task_or_raise(connector, task_id)

    updated: Task = await connector.update(task, **payload.model_dump())
    logger.debug(f"Task replaced: {task_id}")
    return updated
