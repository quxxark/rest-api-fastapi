import pytest
from http import HTTPStatus


@pytest.mark.smoke
class TestHealthCheck:
    
    def test_health_check(self, health_client):
        response = health_client()
        
        assert response.status_code == HTTPStatus.OK, f"Expected status code {HTTPStatus.OK}, got {response.status_code}"
        data = response.json()
        assert "status" in data, "Response should contain 'status' field"
        assert data["status"] == "OK", f"Expected status 'OK', got '{data['status']}'"