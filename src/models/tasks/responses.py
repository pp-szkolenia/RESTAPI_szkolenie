from datetime import date, datetime

from pydantic import BaseModel, ConfigDict


class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    task_id: int
    title: str
    priority: int | None
    is_completed: bool
    due_date: date | None
    owner_id: int | None
    created_at: datetime


class GetSingleTaskResponse(BaseModel):
    result: TaskResponse


class GetAllTasksResponse(BaseModel):
    count: int
    result: list[TaskResponse]


class PostTaskResponse(BaseModel):
    message: str
    details: TaskResponse


class PostTasksBulkResponse(BaseModel):
    message: str
    count: int
    details: list[TaskResponse]


class PutTaskResponse(BaseModel):
    message: str
    new_value: TaskResponse


class PatchTaskResponse(BaseModel):
    message: str
    updated_fields: list[str]
    new_value: TaskResponse
