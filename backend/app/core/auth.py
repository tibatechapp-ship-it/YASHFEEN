"""Minimal production API-key gate for the non-clinical prototype."""

import hmac

from fastapi import Header, HTTPException

from backend.app.config import Settings


def require_api_access(
    x_api_key: str | None = Header(default=None, alias="X-API-Key"),
) -> None:
    """Require a high-entropy shared key in production; development remains local-friendly."""
    try:
        settings = Settings.from_environment()
    except ValueError as exc:
        raise HTTPException(
            status_code=503,
            detail="Application environment is not configured safely.",
        ) from exc
    if settings.app_env != "production":
        return

    expected = settings.api_key
    if expected is None or len(expected) < 32:
        raise HTTPException(
            status_code=503,
            detail="Production API access is not configured safely.",
        )
    if x_api_key is None or not hmac.compare_digest(x_api_key, expected):
        raise HTTPException(
            status_code=401,
            detail="A valid API key is required.",
            headers={"WWW-Authenticate": "ApiKey"},
        )
