from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_metrics():
    client.get("/")
    assert "http_requests_total" in client.get("/metrics/").text
