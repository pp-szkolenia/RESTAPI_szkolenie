from fastapi import FastAPI

from routers.meta import router as meta_router
from routers.users import router as users_router
from routers.tasks import router as tasks_router
from core.error_handlers import handle_duplicate_record
from core.exceptions import DuplicateRecordError
from core.logging import configure_logging
from core.middleware import log_requests


configure_logging()


app = FastAPI(
    title="Task Manager API",
    description="REST API for managing users and their tasks",
    version="0.2.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

app.middleware("http")(log_requests)

app.add_exception_handler(DuplicateRecordError, handle_duplicate_record)

app.include_router(meta_router)
app.include_router(users_router)
app.include_router(tasks_router)
