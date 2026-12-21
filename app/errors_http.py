import structlog
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from app.core import errors as e

STATUS = {e.NotFound: 404, e.Conflict: 409, e.ProviderError: 502,
          e.UnsupportedFile: 415, e.FileTooLarge: 413, e.BadDocument: 422}


def reply(status: int, code: str, message: str) -> JSONResponse:
    return JSONResponse({"error": {"code": code, "message": message}}, status_code=status)


def register(app):
    @app.exception_handler(e.AppError)
    def app_error(_, exc):
        return reply(STATUS.get(type(exc), 500), exc.code, str(exc))

    @app.exception_handler(RequestValidationError)
    def invalid(_, exc):
        return reply(422, "invalid_input", "; ".join(f"{x['loc'][-1]}: {x['msg']}" for x in exc.errors()))

    @app.exception_handler(HTTPException)
    def http(_, exc):
        return reply(exc.status_code, "http_error", str(exc.detail))

    @app.exception_handler(Exception)
    def unexpected(_, exc):
        structlog.get_logger().error("unexpected", error=repr(exc))
        return reply(500, "internal_error", "Unexpected error")
