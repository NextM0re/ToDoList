from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

import app.domain.exceptions.base as base


EXCEPTION_STATUS_CODES: dict[type[base.DomainError], int] = {
    base.UnauthorizedError: 401,
    base.NotFoundError: 404,
    base.ConflictError: 409,
    base.ForbiddenError: 403,
    base.BusinessValidationError: 422,
}


def _register_domain_handler(app: FastAPI, error_type: type[base.DomainError], status_code: int) -> None:
    @app.exception_handler(error_type)
    async def handle_domain_error(request: Request, exc: base.DomainError) -> JSONResponse:
        return JSONResponse(
            status_code=status_code,
            headers={"WWW-Authenticate": "Bearer"} if status_code == 401 else None,
            content={"detail": exc.public_message},
        )


def register_exception_handlers(app: FastAPI) -> None:
    for error_type, status_code in EXCEPTION_STATUS_CODES.items():
        _register_domain_handler(app, error_type, status_code)
