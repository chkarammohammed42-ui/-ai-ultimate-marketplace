
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["project"] == "LATINEDROP"

def test_chat_requires_message():
    response = client.post("/chat", json={})
    assert response.status_code == 422
