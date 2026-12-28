from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.domain.exceptions.base import (
    BusinessValidationError,
    ConflictError,
    DomainError,
    ForbiddenError,
    NotFoundError,
)


EXCEPTION_STATUS_CODES: dict[type[DomainError], int] = {
    NotFoundError: 404,
    ConflictError: 409,
    ForbiddenError: 403,
    BusinessValidationError: 422,
}


def _register_domain_handler(app: FastAPI, error_type: type[DomainError], status_code: int) -> None:
    @app.exception_handler(error_type)
    async def handle_domain_error(request: Request, exc: DomainError) -> JSONResponse:
        return JSONResponse(
            status_code=status_code,
            content={"detail": exc.public_message},
        )


def register_exception_handlers(app: FastAPI) -> None:
    for error_type, status_code in EXCEPTION_STATUS_CODES.items():
        _register_domain_handler(app, error_type, status_code)
