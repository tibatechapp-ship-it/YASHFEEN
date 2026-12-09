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


def test_half_open_probe_closes_after_recovery(monkeypatch: pytest.MonkeyPatch) -> None:
    clock = [100.0]
    monkeypatch.setattr("backend.app.utils.circuit_breaker.time.monotonic", lambda: clock[0])
    breaker = CircuitBreaker(failure_threshold=1, reset_timeout=5)

    async def fail() -> str:
        raise RuntimeError("temporary failure")

    async def succeed() -> str:
        return "recovered"

    async def exercise() -> None:
        with pytest.raises(RuntimeError):
            await breaker.call(fail)
        assert breaker.state is CircuitState.OPEN
        clock[0] = 106.0
        assert await breaker.call(succeed) == "recovered"
        assert breaker.state is CircuitState.CLOSED
        assert breaker.failures == 0

    asyncio.run(exercise())


def test_failed_half_open_probe_reopens_circuit(monkeypatch: pytest.MonkeyPatch) -> None:
    clock = [100.0]
    monkeypatch.setattr("backend.app.utils.circuit_breaker.time.monotonic", lambda: clock[0])
    breaker = CircuitBreaker(failure_threshold=1, reset_timeout=5)

    async def fail() -> str:
        raise RuntimeError("still unavailable")

    async def exercise() -> None:
        with pytest.raises(RuntimeError):
            await breaker.call(fail)
        clock[0] = 106.0
        with pytest.raises(RuntimeError):
            await breaker.call(fail)
        assert breaker.state is CircuitState.OPEN
        assert breaker.opened_at == 106.0

    asyncio.run(exercise())
