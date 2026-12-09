import logging

from core.security import ensure_owner_or_admin
from db.db_connector import DBConnector
from db.models import Task
from models import TaskReplace, TokenData
from use_cases.tasks._shared import get_task_or_raise

logger: logging.Logger = logging.getLogger(__name__)


async def replace_task(
    connector: DBConnector, task_id: int, payload: TaskReplace, actor: TokenData
) -> Task:
    task: Task = await get_task_or_raise(connector, task_id)
    ensure_owner_or_admin(actor, task.owner_id)
    if payload.owner_id is not None:
        ensure_owner_or_admin(actor, payload.owner_id)

    updated: Task = await connector.update(task, **payload.model_dump())
    logger.debug(f"Task replaced: {task_id}")
    return updated
