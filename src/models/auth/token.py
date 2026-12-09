from pydantic import BaseModel


class TokenData(BaseModel):
    user_id: int
    is_admin: bool
