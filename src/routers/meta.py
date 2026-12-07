from fastapi import APIRouter


router = APIRouter(tags=["meta"])


@router.get("/", description="Root endpoint")
async def root() -> dict:
    return {"message": "Task Manager API is running",
            "docs_url": "/api/docs"}


@router.get("/health", description="Health check")
async def health() -> dict:
    return {"status": "ok", "database": "in-memory"}
