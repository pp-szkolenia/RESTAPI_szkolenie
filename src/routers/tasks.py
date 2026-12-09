from fastapi import APIRouter, status, Depends, Query

from models import (TaskCreate, TaskPatch, TaskReplace, GetSingleTaskResponse,
                    GetAllTasksResponse, PostTasksBulkResponse, PutTaskResponse,
                    PostTaskResponse, PatchTaskResponse, TaskFilters, TokenData)
from controllers.tasks_controller import TasksController
from pydantic import Field
from typing import Annotated
from core.config import config
from core.security import get_current_user
from db.db_connector import DBConnector, get_db_connector


MAX_BULK_SIZE: int = config["app"]["max_bulk_size"]
router = APIRouter(tags=["tasks"], prefix="/tasks")


def get_controller(connector: DBConnector = Depends(get_db_connector)) -> TasksController:
    return TasksController(connector)


@router.get("", description="Get all tasks", response_model=GetAllTasksResponse)
async def get_tasks(filters: Annotated[TaskFilters, Query()],
                    controller: TasksController = Depends(get_controller)) -> GetAllTasksResponse:
    return await controller.list_tasks(filters)


@router.get("/{task_id}", description="Get a single task", response_model=GetSingleTaskResponse)
async def get_task(task_id: int, controller: TasksController = Depends(get_controller)) -> GetSingleTaskResponse:
    return await controller.get_task(task_id)


@router.post("", description="Add a new task", status_code=status.HTTP_201_CREATED,
             response_model=PostTaskResponse)
async def create_task(payload: TaskCreate, controller: TasksController = Depends(get_controller),
                      actor: TokenData = Depends(get_current_user)) -> PostTaskResponse:
    return await controller.create_task(payload, actor)


@router.post("/bulk", status_code=status.HTTP_201_CREATED, response_model=PostTasksBulkResponse,
             description="Add many tasks in a single request")
async def create_tasks_bulk(payload: Annotated[list[TaskCreate], Field(max_length=MAX_BULK_SIZE)],
                            controller: TasksController = Depends(get_controller),
                            actor: TokenData = Depends(get_current_user)) -> PostTasksBulkResponse:
    return await controller.create_tasks_bulk(payload, actor)


@router.put("/{task_id}", description="Replace a task", response_model=PutTaskResponse)
async def replace_task(task_id: int, payload: TaskReplace,
                       controller: TasksController = Depends(get_controller),
                       actor: TokenData = Depends(get_current_user)) -> PutTaskResponse:
    return await controller.replace_task(task_id, payload, actor)


@router.patch("/{task_id}", description="Patch a task", response_model=PatchTaskResponse)
async def patch_task(task_id: int, payload: TaskPatch,
                     controller: TasksController = Depends(get_controller),
                     actor: TokenData = Depends(get_current_user)) -> PatchTaskResponse:
    return await controller.patch_task(task_id, payload, actor)


@router.delete("/{task_id}", description="Delete a task", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: int, controller: TasksController = Depends(get_controller),
                      actor: TokenData = Depends(get_current_user)) -> None:
    return await controller.delete_task(task_id, actor)
