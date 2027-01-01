from fastapi.testclient import TestClient

from app import main

client = TestClient(main.app)

def request_scenarios():
    return client.post("/scenarios", json={"text": "Users can log in"})
    

def test_scenario_generator_returns_scenarios_when_provided_with_valid_requirement(monkeypatch):
    monkeypatch.setattr(main, "generate_scenarios", lambda text: ["Valid login"])

    response = request_scenarios()

    assert response.json() == {"scenarios": ["Valid login"]}


def test_scenario_generator_rejects_too_short_requirement():
    response = client.post("/scenarios", json={"text": "Login"})

    assert response.status_code == 422


def test_scenario_generator_rejects_empty_requirement():
    response = client.post("/scenarios", json={"text": ""})

    assert response.status_code == 422


def test_scenario_generator_rejects_non_requirement(monkeypatch):
    monkeypatch.setattr(main, "generate_scenarios", lambda text: [])

    response = client.post("/scenarios", json={"text": "This is not a requirement"})

    assert response.status_code == 422


def test_scenario_generator_rejects_too_many_requests(monkeypatch):
    monkeypatch.setattr(main, "generate_scenarios", lambda text: ["Valid login"])

    for _ in range(5):
        response = request_scenarios()
        assert response.status_code == 200

    response = client.post("/scenarios", json={"text": "Users can log in"})
    assert response.status_code == 429


def test_scenario_generator_allows_requests_after_waiting(monkeypatch):
    monkeypatch.setattr(main, "generate_scenarios", lambda text: ["Valid login"])
    monkeypatch.setattr(main, "current_time_in_seconds", lambda: 1000)
    for _ in range(5):
        request_scenarios()
    assert request_scenarios().status_code == 429
    
    monkeypatch.setattr(main, "current_time_in_seconds", lambda: 1061)
    
    assert request_scenarios().status_code == 200


def test_scenario_generator_rejects_requirement_exceeding_max_length():
    long_requirement = "A" * 1001  # 1001 characters
    response = client.post("/scenarios", json={"text": long_requirement})

    assert response.status_code == 422