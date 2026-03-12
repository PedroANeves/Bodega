from fastapi.testclient import TestClient


def test_api():
    client = TestClient(app)
    response = client.get("/")

    assert response.json() == {"message": "Welcome to Bodega API"}
    assert response.status_code == 200
