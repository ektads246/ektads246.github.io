from fastapi.testclient import TestClient

from app import main

client = TestClient(main.app)


def test_anthropic_api_returns_scenarios_when_provided_with_valid_requirement(monkeypatch):
    monkeypatch.setattr(main, "generate_scenarios", lambda text: ["Valid login"])

    response = client.post("/scenarios", json={"text": "Users can log in"})

    assert response.json() == {"scenarios": ["Valid login"]}


def test_anthropic_api_rejects_too_short_requirement():
    response = client.post("/scenarios", json={"text": "Login"})

    assert response.status_code == 422