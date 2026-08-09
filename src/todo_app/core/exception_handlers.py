from http import HTTPStatus
from fastapi.responses import JSONResponse
from fastapi import Request, FastAPI

from todo_app.core.exceptions import ConflictError, NotFoundError


ERROR_STATUS_MAP: dict[type[Exception], HTTPStatus] = {
    NotFoundError: HTTPStatus.NOT_FOUND,
    ConflictError: HTTPStatus.CONFLICT,
}


def make_domain_error_handler(status_code: HTTPStatus):
    async def handler(request: Request, exc: Exception):
        return JSONResponse(content={"detail": str(exc)}, status_code=status_code)

    return handler


def register_error_handlers(app: FastAPI) -> None:
    for exc, code in ERROR_STATUS_MAP.items():
        app.add_exception_handler(exc, make_domain_error_handler(code))
