from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.domain.exceptions import base

EXCEPTION_STATUS_CODES: dict[type[base.DomainError], int] = {
    base.UnauthorizedError: 401,
    base.NotFoundError: 404,
    base.ConflictError: 409,
    base.ForbiddenError: 403,
    base.BusinessValidationError: 422,
}


def _register_domain_handler(
    app: FastAPI, error_type: type[base.DomainError], status_code: int
) -> None:
    """Maps a domain error and its subclasses to an HTTP status code."""

    @app.exception_handler(error_type)
    async def handle_domain_error(
        request: Request, exc: base.DomainError
    ) -> JSONResponse:
        """Returns a public error and a Bearer challenge for 401."""
        return JSONResponse(
            status_code=status_code,
            headers={"WWW-Authenticate": "Bearer"}
            if status_code == 401
            else None,
            content={"detail": exc.public_message},
        )


def register_exception_handlers(app: FastAPI) -> None:
    """Registers handlers for invalid requests and domain errors."""

    @app.exception_handler(RequestValidationError)
    async def handle_request_validation(
        _request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        """Reports invalid fields without echoing their values."""
        # A missing field can put the entire request body in `input`.
        detail = [
            {"loc": error["loc"], "type": error["type"], "msg": error["msg"]}
            for error in exc.errors()
        ]
        return JSONResponse(status_code=422, content={"detail": detail})

    for error_type, status_code in EXCEPTION_STATUS_CODES.items():
        _register_domain_handler(app, error_type, status_code)
