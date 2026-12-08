from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: int
    username: str
    email: EmailStr
    is_admin: bool
    created_at: datetime


class GetSingleUserResponse(BaseModel):
    result: UserResponse


class GetAllUsersResponse(BaseModel):
    count: int
    result: list[UserResponse]


class PostUserResponse(BaseModel):
    message: str
    details: UserResponse


class PostUsersBulkResponse(BaseModel):
    message: str
    count: int
    details: list[UserResponse]


class PutUserResponse(BaseModel):
    message: str
    new_value: UserResponse


class PatchUserResponse(BaseModel):
    message: str
    updated_fields: list[str]
    new_value: UserResponse
