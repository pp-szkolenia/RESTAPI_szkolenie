from fastapi import Request, status
from fastapi.responses import JSONResponse

from core.exceptions import DuplicateRecordError


async def handle_duplicate_record(request: Request, error: DuplicateRecordError) -> JSONResponse:
    return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": str(error)})
