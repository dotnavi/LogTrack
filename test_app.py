import pytest
from app import app

@pytest.fixture
def client():
    # This sets up a "virtual" version of your app to test against
    with app.test_client() as client:
        yield client

def test_health_endpoint(client):
    """Test if the health check returns 200 OK"""
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json['status'] == "up"

def test_log_analysis_logic(client):
    """Test if the API correctly counts INFO, WARNING, and ERROR logs"""
    data = {
        "logs": [
            "INFO: User logged in",
            "ERROR: Database connection failed",
            "WARNING: High memory usage",
            "ERROR: Disk full"
        ]
    }
    response = client.post('/analyze', json=data)
    
    assert response.status_code == 200
    assert response.json['summary']['INFO'] == 1
    assert response.json['summary']['WARNING'] == 1
    assert response.json['summary']['ERROR'] == 2
    assert response.json['total_processed'] == 4

def test_invalid_input(client):
    """Test if the API handles missing 'logs' key gracefully"""
    response = client.post('/analyze', json={})
    assert response.status_code == 400
    assert "error" in response.json