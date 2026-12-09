from pydantic import BaseModel, EmailStr, Field, model_validator


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    email: EmailStr = Field(max_length=120)
    password: str = Field(max_length=100)
    is_admin: bool = False


class UserReplace(UserCreate):
    pass


class UserPatch(UserCreate):
    username: str | None = Field(default=None, min_length=3, max_length=30)
    email: EmailStr | None = Field(default=None, max_length=120)
    password: str | None = Field(default=None, max_length=100)
    is_admin: bool | None = None

    @model_validator(mode="after")
    def at_least_one_field(self) -> "UserPatch":
        if not self.model_fields_set:
            raise ValueError("At least one field has to be provided")
        return self


class UserFilters(BaseModel):
    is_admin: bool | None = None
    username_contains: str | None = None
