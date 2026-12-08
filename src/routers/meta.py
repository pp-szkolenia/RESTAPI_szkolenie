from fastapi import APIRouter
from models import RootResponse, HealthResponse


router = APIRouter(tags=["meta"])


@router.get("/", description="Root endpoint", response_model=RootResponse)
async def root() -> RootResponse:
    return RootResponse(message="Task Manager API is running", docs_url="/api/docs")


@router.get("/health", description="Health check", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse(status="ok", database="in-memory")
