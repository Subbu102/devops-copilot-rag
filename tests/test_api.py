"""Test API Endpoints"""
import pytest
from fastapi.testclient import TestClient
from main import app


client = TestClient(app)


def test_root():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "DevOps Copilot RAG" in response.json()["message"]


def test_version():
    """Test version endpoint"""
    response = client.get("/version")
    assert response.status_code == 200
    assert "version" in response.json()


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert "services" in data


@pytest.mark.asyncio
async def test_query():
    """Test query endpoint"""
    payload = {
        "query": "How do I troubleshoot a pod crash?",
        "max_results": 5
    }
    response = client.post("/api/v1/query", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "answer" in data
    assert "confidence_score" in data


@pytest.mark.asyncio
async def test_query_validation():
    """Test query validation"""
    payload = {
        "query": "",  # Empty query
    }
    response = client.post("/api/v1/query", json=payload)
    # Should fail validation or return error
    assert response.status_code in [400, 422, 500]
