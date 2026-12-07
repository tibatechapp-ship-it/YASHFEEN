from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_safety_disallows_clinical_use() -> None:
    response = client.get("/api/v1/safety")
    assert response.status_code == 200
    assert response.json()["clinical_use"] == "not_permitted"


def test_agent_does_not_diagnose() -> None:
    response = client.post(
        "/api/v1/agent",
        json={"message": "I have chest pain. What disease is this?"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "prototype"
    assert "No medical interpretation" in body["message"]


def test_unknown_request_fields_rejected() -> None:
    response = client.post(
        "/api/v1/agent",
        json={"message": "hello", "patient_id": "sensitive"},
    )
    assert response.status_code == 422


def test_oversized_request_rejected() -> None:
    response = client.post("/api/v1/agent", json={"message": "x" * 2001})
    assert response.status_code == 422
