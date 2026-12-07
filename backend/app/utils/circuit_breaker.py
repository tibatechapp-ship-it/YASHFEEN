"""Small async circuit breaker with CLOSED, OPEN, and HALF_OPEN states."""

import asyncio
import time
from collections.abc import Awaitable, Callable
from enum import Enum
from typing import TypeVar

from backend.app.core.exceptions import CircuitOpenError

T = TypeVar("T")


class CircuitState(str, Enum):
    CLOSED = "closed"
    OPEN = "open"
    HALF_OPEN = "half_open"


class CircuitBreaker:
    def __init__(self, failure_threshold: int = 3, reset_timeout: float = 30.0) -> None:
        if failure_threshold < 1 or reset_timeout <= 0:
            raise ValueError("failure_threshold and reset_timeout must be positive")
        self.failure_threshold = failure_threshold
        self.reset_timeout = reset_timeout
        self.state = CircuitState.CLOSED
        self.failures = 0
        self.opened_at = 0.0
        self._half_open_lock = asyncio.Lock()

    async def call(self, operation: Callable[[], Awaitable[T]]) -> T:
        if self.state is CircuitState.OPEN:
            if time.monotonic() - self.opened_at < self.reset_timeout:
                raise CircuitOpenError("circuit is open")
            self.state = CircuitState.HALF_OPEN

        if self.state is CircuitState.HALF_OPEN:
            if self._half_open_lock.locked():
                raise CircuitOpenError("half-open probe already in progress")
            async with self._half_open_lock:
                return await self._probe(operation)

        try:
            result = await operation()
        except Exception:
            self.failures += 1
            if self.failures >= self.failure_threshold:
                self._open()
            raise
        self.failures = 0
        return result

    async def _probe(self, operation: Callable[[], Awaitable[T]]) -> T:
        try:
            result = await operation()
        except Exception:
            self._open()
            raise
        self.failures = 0
        self.state = CircuitState.CLOSED
        return result

    def _open(self) -> None:
        self.state = CircuitState.OPEN
        self.opened_at = time.monotonic()
