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


def test_agent_does_not_diagnose() -> None:
    response = client.post("/api/v1/agent", json={"message": "I have chest pain. What disease is this?"})
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "prototype"
    assert "No medical interpretation" in body["message"]


def test_unknown_request_fields_rejected() -> None:
    response = client.post("/api/v1/agent", json={"message": "hello", "patient_id": "sensitive"})
    assert response.status_code == 422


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
