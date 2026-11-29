from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to Teamflow API",
        "version": "0.1.0",
    }

def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "teamflow-backend",
    }


def test_swagger_documentation():
    response = client.get("/docs")

    assert response.status_code == 200


def test_redoc_documentation():
    response = client.get("/redoc")

    assert response.status_code == 200


def test_openapi_schema():
    response = client.get("openapi.json")

    assert response.status_code == 200
    assert response.json()["info"]["title"] == "Teamflow API"


def test_invalid_endpoint():
    response = client.get("/invalid-endpoint")

    assert response.status_code == 404