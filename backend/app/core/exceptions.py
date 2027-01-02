from typing import Any

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.logging import get_logger
from app.schemas.common import ErrorDetail, ErrorResponse

logger = get_logger(__name__)


class AppException(Exception):
    def __init__(
        self,
        message: str,
        status_code: int = status.HTTP_400_BAD_REQUEST,
        code: str = 'app_error',
        details: list[ErrorDetail] | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.code = code
        self.details = details or []


class DatabaseUnavailableError(AppException):
    def __init__(self, message: str = 'Database service is unavailable.') -> None:
        super().__init__(
            message=message,
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            code='database_unavailable',
        )


class ResourceNotFoundError(AppException):
    def __init__(self, message: str = 'Requested resource was not found.') -> None:
        super().__init__(
            message=message,
            status_code=status.HTTP_404_NOT_FOUND,
            code='not_found',
        )


class InvalidRequestError(AppException):
    def __init__(
        self,
        message: str = 'The request could not be processed.',
        details: list[ErrorDetail] | None = None,
    ) -> None:
        super().__init__(
            message=message,
            status_code=status.HTTP_400_BAD_REQUEST,
            code='invalid_request',
            details=details,
        )


class UnauthorizedError(AppException):
    def __init__(self, message: str = 'Authentication required.') -> None:
        super().__init__(
            message=message,
            status_code=status.HTTP_401_UNAUTHORIZED,
            code='unauthorized',
        )


class ForbiddenError(AppException):
    def __init__(self, message: str = 'You do not have permission to access this resource.') -> None:
        super().__init__(
            message=message,
            status_code=status.HTTP_403_FORBIDDEN,
            code='forbidden',
        )


class ConflictError(AppException):
    def __init__(self, message: str = 'Resource already exists.') -> None:
        super().__init__(
            message=message,
            status_code=status.HTTP_409_CONFLICT,
            code='conflict',
        )


class ConfigurationError(AppException):
    def __init__(self, message: str = 'Server configuration is incomplete.') -> None:
        super().__init__(
            message=message,
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            code='configuration_error',
        )


def _error_json_response(
    status_code: int,
    message: str,
    code: str,
    details: list[ErrorDetail] | None = None,
) -> JSONResponse:
    payload = ErrorResponse(detail=message, code=code, errors=details or [])
    return JSONResponse(status_code=status_code, content=payload.model_dump())


def _format_validation_errors(errors: list[dict[str, Any]]) -> list[ErrorDetail]:
    details: list[ErrorDetail] = []
    for item in errors:
        raw_loc = item.get('loc', ())
        field = '.'.join(str(part) for part in raw_loc if part != 'body') or None
        details.append(ErrorDetail(field=field, message=str(item.get('msg', 'Invalid value'))))
    return details


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppException)
    async def handle_app_exception(_request: Request, exc: AppException) -> JSONResponse:
        return _error_json_response(
            status_code=exc.status_code,
            message=exc.message,
            code=exc.code,
            details=exc.details,
        )

    @app.exception_handler(RequestValidationError)
    async def handle_validation_exception(
        _request: Request,
        exc: RequestValidationError,
    ) -> JSONResponse:
        return _error_json_response(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            message='Request validation failed.',
            code='validation_error',
            details=_format_validation_errors(exc.errors()),
        )

    @app.exception_handler(StarletteHTTPException)
    async def handle_http_exception(
        _request: Request,
        exc: StarletteHTTPException,
    ) -> JSONResponse:
        code = 'not_found' if exc.status_code == status.HTTP_404_NOT_FOUND else 'http_error'
        return _error_json_response(
            status_code=exc.status_code,
            message=str(exc.detail),
            code=code,
        )

    @app.exception_handler(Exception)
    async def handle_unexpected_exception(request: Request, exc: Exception) -> JSONResponse:
        logger.exception('Unhandled exception for %s %s: %s', request.method, request.url.path, exc)
        return _error_json_response(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            message='An internal server error occurred.',
            code='internal_server_error',
        )
