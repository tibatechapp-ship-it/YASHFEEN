"""FastAPI application entry point with privacy-conscious error responses."""

import uuid

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from backend.app.api.routes import router
from backend.app.core.request_limits import RequestBodyLimitMiddleware
from backend.app.core.security_kernel import DISCLAIMER

app = FastAPI(
    title="YASHFEEN",
    version="0.1.0",
    description=DISCLAIMER,
)
app.add_middleware(RequestBodyLimitMiddleware, max_body_bytes=16 * 1024)


@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Request-ID"] = uuid.uuid4().hex
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Cache-Control"] = "no-store"
    response.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    return response


@app.exception_handler(RequestValidationError)
async def validation_error_handler(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    """Return schema errors without echoing submitted values or validation context."""
    safe_errors = [
        {
            "type": error.get("type", "validation_error"),
            "loc": error.get("loc", []),
            "msg": error.get("msg", "Invalid request."),
        }
        for error in exc.errors()
    ]
    return JSONResponse(status_code=422, content={"detail": safe_errors})


app.include_router(router, prefix="/api/v1")
