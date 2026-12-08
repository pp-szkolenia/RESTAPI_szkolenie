from fastapi import APIRouter, Depends
from models import RootResponse, HealthResponse
from db.db_connector import DBConnector, get_db_connector


router = APIRouter(tags=["meta"])


@router.get("/", description="Root endpoint", response_model=RootResponse)
async def root() -> RootResponse:
    return RootResponse(message="Task Manager API is running", docs_url="/api/docs")


@router.get("/health", description="Health check", response_model=HealthResponse)
async def health(connector: DBConnector = Depends(get_db_connector)) -> HealthResponse:
    try:
        await connector.ping()
        database_status = "ok"
    except Exception:
        database_status = "unavailable"

    return HealthResponse(status="ok", database=database_status)
