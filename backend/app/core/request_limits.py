"""Bound request-body size and apply security headers without inspecting or logging content."""

import uuid
from typing import ClassVar

from starlette.responses import JSONResponse


class _RequestBodyTooLarge(Exception):
    """Internal signal used when a streamed request exceeds the configured bound."""


class RequestBodyLimitMiddleware:
    """Pure ASGI middleware enforcing a body limit and consistent response headers."""

    _SECURITY_HEADERS: ClassVar[dict[bytes, bytes]] = {
        b"x-content-type-options": b"nosniff",
        b"x-frame-options": b"DENY",
        b"referrer-policy": b"no-referrer",
        b"cache-control": b"no-store",
        b"content-security-policy": b"default-src 'none'; frame-ancestors 'none'",
        b"permissions-policy": b"camera=(), microphone=(), geolocation=()",
    }

    def __init__(self, app, max_body_bytes: int = 16 * 1024) -> None:
        if max_body_bytes <= 0:
            raise ValueError("max_body_bytes must be positive")
        self.app = app
        self.max_body_bytes = max_body_bytes

    async def __call__(self, scope, receive, send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        async def send_with_security_headers(message):
            if message["type"] == "http.response.start":
                existing = [
                    (key, value)
                    for key, value in message.get("headers", [])
                    if key.lower() not in self._SECURITY_HEADERS
                    and key.lower() != b"x-request-id"
                ]
                existing.extend(self._SECURITY_HEADERS.items())
                existing.append((b"x-request-id", uuid.uuid4().hex.encode("ascii")))
                message = {**message, "headers": existing}
            await send(message)

        headers = dict(scope.get("headers", []))
        raw_length = headers.get(b"content-length")
        if raw_length is not None:
            try:
                content_length = int(raw_length)
                if content_length < 0:
                    raise ValueError
            except ValueError:
                response = JSONResponse(
                    status_code=400,
                    content={"detail": "Invalid Content-Length header."},
                )
                await response(scope, receive, send_with_security_headers)
                return
            if content_length > self.max_body_bytes:
                response = JSONResponse(
                    status_code=413,
                    content={"detail": "Request body exceeds the allowed size."},
                )
                await response(scope, receive, send_with_security_headers)
                return

        received = 0

        async def bounded_receive():
            nonlocal received
            message = await receive()
            if message["type"] == "http.request":
                received += len(message.get("body", b""))
                if received > self.max_body_bytes:
                    raise _RequestBodyTooLarge
            return message

        try:
            await self.app(scope, bounded_receive, send_with_security_headers)
        except _RequestBodyTooLarge:
            response = JSONResponse(
                status_code=413,
                content={"detail": "Request body exceeds the allowed size."},
            )
            await response(scope, receive, send_with_security_headers)
