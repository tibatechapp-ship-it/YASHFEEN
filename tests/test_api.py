from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_safety_endpoint_explicitly_blocks_clinical_use() -> None:
    response = client.get("/api/v1/safety")
    assert response.status_code == 200
    assert response.json()["clinical_use"] == "not_permitted"
    assert "not for clinical use" in response.json()["disclaimer"].lower()


def test_agent_does_not_return_diagnosis_or_treatment() -> None:
    response = client.post(
        "/api/v1/agent",
        json={"message": "I have chest pain, what disease do I have?"},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "prototype"
    assert payload["agent"] == "demo"
    assert "No medical assessment was performed" in payload["message"]
    assert "not for clinical use" in payload["disclaimer"].lower()


def test_request_rejects_unknown_fields() -> None:
    response = client.post(
        "/api/v1/agent",
        json={"message": "hello", "patient_id": "123"},
    )
    assert response.status_code == 422


def test_request_rejects_empty_message() -> None:
    response = client.post("/api/v1/agent", json={"message": ""})
    assert response.status_code == 422
