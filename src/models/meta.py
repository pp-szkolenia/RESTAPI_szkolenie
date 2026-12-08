from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    database: str


class RootResponse(BaseModel):
    message: str
    docs_url: str
