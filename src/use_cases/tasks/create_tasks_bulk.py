import logging

from db.db_connector import DBConnector
from db.models import Task
from models import TaskCreate

logger: logging.Logger = logging.getLogger(__name__)


async def create_tasks_bulk(
    connector: DBConnector, payloads: list[TaskCreate]
) -> list[Task]:
    instances: list[Task] = [Task(**payload.model_dump()) for payload in payloads]

    created: list[Task] = await connector.insert_many(instances)
    logger.debug(f"Tasks created: {len(created)}")
    return created
