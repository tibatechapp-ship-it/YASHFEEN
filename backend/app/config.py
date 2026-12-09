"""Environment settings with safe, non-secret defaults for local development."""

import os
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    app_env: str = "development"
    max_message_chars: int = 2_000
    api_key: str | None = field(default=None, repr=False)

    @classmethod
    def from_environment(cls) -> "Settings":
        environment = os.getenv("APP_ENV", "development")
        if environment not in {"development", "test", "production"}:
            raise ValueError("APP_ENV must be development, test, or production")
        return cls(app_env=environment, api_key=os.getenv("YASHFEEN_API_KEY"))
