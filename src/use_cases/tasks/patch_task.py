import logging

from core.security import ensure_owner_or_admin
from db.db_connector import DBConnector
from db.models import Task
from models import TaskPatch, TokenData
from use_cases.tasks._shared import get_task_or_raise

logger: logging.Logger = logging.getLogger(__name__)


async def patch_task(
    connector: DBConnector, task_id: int, payload: TaskPatch, actor: TokenData
) -> tuple[Task, list[str]]:
    updates: dict = payload.model_dump(exclude_unset=True)

    task: Task = await get_task_or_raise(connector, task_id)
    ensure_owner_or_admin(actor, task.owner_id)
    if updates.get("owner_id") is not None:
        ensure_owner_or_admin(actor, updates["owner_id"])

    updated: Task = await connector.update(task, **updates)
    logger.debug(f"Task patched: {task_id}, fields: {', '.join(updates)}")
    return updated, list(updates)
