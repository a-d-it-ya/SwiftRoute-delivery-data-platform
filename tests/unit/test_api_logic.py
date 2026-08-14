from fastapi.testclient import TestClient
from src.api.main import app


client = TestClient(app)


def test_openapi_schema_available():
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert response.json()["info"]["title"] == "SwiftRoute Logistics Data Platform API"

