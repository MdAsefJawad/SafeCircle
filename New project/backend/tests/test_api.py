from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_url_endpoint_returns_structured_result():
    response = client.post("/api/v1/analyze/url", json={"url": "https://example.com"})
    assert response.status_code == 200
    body = response.json()
    assert body["outcome"] == "clear"
    assert "checks_performed" in body and "limitations" in body


def test_message_length_is_bounded():
    response = client.post("/api/v1/analyze/message", json={"message": "x" * 12001})
    assert response.status_code == 422


def test_screenshot_rejects_non_image():
    response = client.post("/api/v1/analyze/screenshot", files={"file": ("x.txt", b"hello", "text/plain")})
    assert response.status_code == 415


def test_screenshot_validates_signature_and_discloses_unavailable_analysis():
    response = client.post("/api/v1/analyze/screenshot", files={"file": ("x.png", b"\x89PNG\r\n\x1a\nvalid", "image/png")})
    assert response.status_code == 200
    assert response.json()["outcome"] == "unavailable"
