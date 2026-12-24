from fastapi.testclient import TestClient
from oncall_assistant.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "alive"}

def test_readiness():
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json() == {"ready": True}
