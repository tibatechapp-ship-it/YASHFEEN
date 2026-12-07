import asyncio

import pytest

from backend.app.core.exceptions import CircuitOpenError
from backend.app.utils.circuit_breaker import CircuitBreaker, CircuitState


def test_circuit_opens_after_threshold() -> None:
    breaker = CircuitBreaker(failure_threshold=2, reset_timeout=10)

    async def fail() -> str:
        raise RuntimeError("dependency unavailable")

    async def exercise() -> None:
        for _ in range(2):
            with pytest.raises(RuntimeError):
                await breaker.call(fail)
        assert breaker.state is CircuitState.OPEN
        with pytest.raises(CircuitOpenError):
            await breaker.call(fail)

    asyncio.run(exercise())


def test_successful_call_keeps_circuit_closed() -> None:
    breaker = CircuitBreaker()

    async def succeed() -> str:
        return "ok"

    assert asyncio.run(breaker.call(succeed)) == "ok"
    assert breaker.state is CircuitState.CLOSED
