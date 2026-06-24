from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_soma():
    resp = client.get("/soma", params={"a": 2, "b": 3})
    assert resp.status_code == 200
    assert resp.json()["resultado"] == 5
