from fastapi import FastAPI

from routers.meta import router as meta_router


app = FastAPI(
    title="Task Manager API",
    description="REST API for managing users and their tasks",
    version="0.2.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)


app.include_router(meta_router)
