from datetime import datetime
from fastapi import APIRouter, status, HTTPException

from data import tasks
from models import TaskCreate


router = APIRouter(tags=["tasks"], prefix="/tasks")


@router.get("", description="Get all tasks")
async def get_tasks() -> dict:
    return {
        "count": len(tasks),
        "results": tasks
    }


@router.get("/{task_id}", description="Get a single task")
async def get_task(task_id: int) -> dict:
    for task in tasks:
        if task["task_id"] == task_id:
            return {"result": task}

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Task with id {task_id} does not exist"
    )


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
