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


@router.post(
    "/bulk", status_code=status.HTTP_201_CREATED,
    description="Add many tasks in a single request"
)
async def create_tasks_bulk(payload: list[TaskCreate]) -> dict:
    new_tasks: list[dict] = []
    next_id: int = max(task["task_id"] for task in tasks) + 1

    for index, item in enumerate(payload):
        new_tasks.append(
            {
                "task_id": next_id + index,
                **item.model_dump(),
                "created_at": datetime.now()
            }
        )
    tasks.extend(new_tasks)
    return {
        "message": f"{len(new_tasks)} new tasks added",
        "count": len(new_tasks),
        "details": new_tasks
    }
