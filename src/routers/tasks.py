from datetime import datetime
from fastapi import APIRouter, status

from data import tasks
from models import TaskCreate


router = APIRouter(tags=["tasks"], prefix="/tasks")


@router.get("", description="Get all tasks")
async def get_tasks() -> dict:
    return {
        "count": len(tasks),
        "results": tasks
    }


@router.post("", description="Add a new task", status_code=status.HTTP_201_CREATED)
async def create_task(payload: TaskCreate) -> dict:
    new_task: dict = {
        "task_id": max(task["task_id"] for task in tasks) + 1,
        **payload.model_dump(),
        "created_at": datetime.now()
    }

    tasks.append(new_task)
    return {
        "message": "New task added",
        "details": new_task
    }
