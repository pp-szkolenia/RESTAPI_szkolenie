import logging

from core.security import ensure_admin
from db.db_connector import DBConnector
from db.models import Task
from models import TaskCreate, TokenData

logger: logging.Logger = logging.getLogger(__name__)


async def create_tasks_bulk(
    connector: DBConnector, payloads: list[TaskCreate], actor: TokenData
) -> list[Task]:
    ensure_admin(actor)

    instances: list[Task] = [Task(**payload.model_dump()) for payload in payloads]

    created: list[Task] = await connector.insert_many(instances)
    logger.debug(f"Tasks created: {len(created)}")
    return created
