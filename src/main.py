from fastapi import FastAPI


app = FastAPI(
    title="Task Manager API",
    description="REST API for managing users and their tasks",
    version="0.1.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)


@app.get("/", description="Root endpoint")
async def root() -> dict:
    return {"message": "Task Manager API is running",
            "docs_url": "/api/docs"}


@app.get("/health", description="Health check")
async def health() -> dict:
    return {"status": "ok"}
