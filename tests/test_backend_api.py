import pytest
from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def development_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.delenv("YASHFEEN_API_KEY", raising=False)


def test_health() -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_safety_disallows_clinical_use() -> None:
    response = client.get("/api/v1/safety")
    assert response.status_code == 200
    assert response.json()["clinical_use"] == "not_permitted"


def test_api_responses_include_security_headers_and_request_id() -> None:
    response = client.get("/api/v1/health")
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["x-frame-options"] == "DENY"
    assert response.headers["cache-control"] == "no-store"
    assert response.headers["referrer-policy"] == "no-referrer"
    assert len(response.headers["x-request-id"]) == 32


def test_agent_does_not_diagnose() -> None:
    response = client.post(
        "/api/v1/agent",
        json={"message": "I have chest pain. What disease is this?"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "prototype"
    assert "No medical interpretation" in body["message"]


def test_unknown_request_fields_rejected_without_echoing_values() -> None:
    response = client.post(
        "/api/v1/agent",
        json={"message": "hello", "patient_id": "sensitive-value-must-not-echo"},
    )
    assert response.status_code == 422
    assert "sensitive-value-must-not-echo" not in response.text


def test_oversized_request_rejected() -> None:
    response = client.post("/api/v1/agent", json={"message": "x" * 2001})
    assert response.status_code == 422


def test_production_agent_requires_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("YASHFEEN_API_KEY", "k" * 40)
    response = client.post("/api/v1/agent", json={"message": "hello"})
    assert response.status_code == 401
    response = client.post(
        "/api/v1/agent", json={"message": "hello"}, headers={"X-API-Key": "k" * 40}
    )
    assert response.status_code == 200


def test_production_rejects_missing_or_weak_server_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("YASHFEEN_API_KEY", "short")
    response = client.post("/api/v1/agent", json={"message": "hello"})
    assert response.status_code == 503


def test_production_rejects_wrong_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("YASHFEEN_API_KEY", "s" * 40)
    response = client.post(
        "/api/v1/agent", json={"message": "hello"}, headers={"X-API-Key": "x" * 40}
    )
    assert response.status_code == 401


def test_invalid_application_environment_fails_closed(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "prod")
    response = client.post("/api/v1/agent", json={"message": "hello"})
    assert response.status_code == 503


def test_request_body_limit_rejects_oversized_payload_without_echoing_body() -> None:
    marker = "body-marker-must-not-be-reflected"
    response = client.post(
        "/api/v1/agent",
        content=(marker + ("x" * (16 * 1024))).encode(),
        headers={"content-type": "application/json"},
    )
    assert response.status_code == 413
    assert marker not in response.text
    assert response.json() == {"detail": "Request body exceeds the allowed size."}
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["cache-control"] == "no-store"
    assert len(response.headers["x-request-id"]) == 32


def test_streamed_request_body_without_content_length_is_bounded() -> None:
    import asyncio

    from backend.app.core.request_limits import RequestBodyLimitMiddleware

    messages = iter(
        [
            {"type": "http.request", "body": b"123", "more_body": True},
            {"type": "http.request", "body": b"45", "more_body": False},
        ]
    )
    sent = []

    async def app(scope, receive, send) -> None:
        while True:
            message = await receive()
            if not message.get("more_body", False):
                break
        await send({"type": "http.response.start", "status": 200, "headers": []})
        await send({"type": "http.response.body", "body": b"ok"})

    async def receive():
        return next(messages)

    async def send(message) -> None:
        sent.append(message)

    scope = {
        "type": "http",
        "asgi": {"version": "3.0"},
        "http_version": "1.1",
        "method": "POST",
        "scheme": "http",
        "path": "/",
        "raw_path": b"/",
        "query_string": b"",
        "headers": [],
        "server": ("test", 80),
        "client": ("test", 1234),
    }
    middleware = RequestBodyLimitMiddleware(app, max_body_bytes=4)
    asyncio.run(middleware(scope, receive, send))

    response_start = next(message for message in sent if message["type"] == "http.response.start")
    assert response_start["status"] == 413
    response_headers = dict(response_start["headers"])
    assert response_headers[b"x-content-type-options"] == b"nosniff"
    assert b"x-request-id" in response_headers


def test_settings_repr_does_not_expose_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    from backend.app.config import Settings

    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("YASHFEEN_API_KEY", "synthetic-secret-value-for-test-only")
    settings = Settings.from_environment()
    assert "synthetic-secret-value-for-test-only" not in repr(settings)
