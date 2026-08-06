import pytest
from fastapi.testclient import TestClient
 
from app import api as api_module
from app.api import app
 
client = TestClient(app)
 
FAKE_KNOWLEDGE = [
    {
        "id": "net_001",
        "symptom": "Cannot connect to WiFi",
        "diagnostic_question": "Is the WiFi adapter enabled?",
    }
]
 
FAKE_RULES = [
    {
        "rule_id": "R1",
        "source_reference": "net_001",
        "conditions": ["symptom_wifi_down", "cause_adapter_disabled"],
        "conclusion": {
            "cause": "WiFi adapter is disabled",
            "recommendation": "Enable the adapter in settings",
        },
        "confidence": 0.9,
    }
]
 
 
@pytest.fixture(autouse=True)
def patch_loaders(monkeypatch):
    monkeypatch.setattr(api_module, "load_knowledge", lambda category: FAKE_KNOWLEDGE)
    monkeypatch.setattr(api_module, "load_rules", lambda category: FAKE_RULES)
 
 
# Step 1: GET /categories
def test_get_categories():
    response = client.get("/categories")
    assert response.status_code == 200
    data = response.json()
    assert {"id": "networking", "name": "Networking"} in data
 
 
# Step 2: GET /categories/{category}/symptoms
def test_get_symptoms_valid_category():
    response = client.get("/categories/networking/symptoms")
    assert response.status_code == 200
    assert response.json() == [{"id": "net_001", "symptom": "Cannot connect to WiFi"}]
 
 
def test_get_symptoms_invalid_category():
    response = client.get("/categories/not_a_category/symptoms")
    assert response.status_code == 404
    assert response.json()["detail"] == "Category not found."
 
 
# Step 3: GET /symptoms/{category}/{symptom_id}
def test_get_question_valid_symptom():
    response = client.get("/symptoms/networking/net_001")
    assert response.status_code == 200
    assert response.json() == {
        "id": "net_001",
        "symptom": "Cannot connect to WiFi",
        "question": "Is the WiFi adapter enabled?",
    }
 
 
def test_get_question_invalid_symptom():
    response = client.get("/symptoms/networking/does_not_exist")
    assert response.status_code == 404
    assert response.json()["detail"] == "Symptom not found."
 
 
# Step 4: POST /diagnose
def test_diagnose_answer_no_includes_cause_condition():
    response = client.post(
        "/diagnose",
        json={"category": "networking", "symptom_id": "net_001", "answer": "no"},
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["rule_id"] == "R1"
    assert data[0]["cause"] == "WiFi adapter is disabled"
    assert data[0]["recommendation"] == "Enable the adapter in settings"
    assert data[0]["confidence"] == 0.9
 
 #Test diagnosos answer
def test_diagnose_answer_yes_only_first_condition():
    response = client.post(
        "/diagnose",
        json={"category": "networking", "symptom_id": "net_001", "answer": "yes"},
    )
    assert response.status_code == 200
 
  #Test diagnosos answer if invalid
def test_diagnose_invalid_symptom():
    response = client.post(
        "/diagnose",
        json={"category": "networking", "symptom_id": "bad_id", "answer": "no"},
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Symptom not found."
 
 
def test_diagnose_no_matching_rule(monkeypatch):
    monkeypatch.setattr(api_module, "load_rules", lambda category: [])
    response = client.post(
        "/diagnose",
        json={"category": "networking", "symptom_id": "net_001", "answer": "no"},
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Rule not found."

