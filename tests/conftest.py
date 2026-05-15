"""Pytest Configuration"""
import pytest
import sys
from pathlib import Path

# Add app to path
sys.path.insert(0, str(Path(__file__).parent))


@pytest.fixture
def sample_documents():
    """Sample documents for testing"""
    return [
        {
            'content': 'Kubernetes is a container orchestration platform.',
            'source': 'kubernetes_docs',
            'metadata': {'type': 'kubernetes'}
        },
        {
            'content': 'Terraform enables infrastructure as code.',
            'source': 'terraform_docs',
            'metadata': {'type': 'terraform'}
        }
    ]


@pytest.fixture
def sample_query():
    """Sample query for testing"""
    return "How do I deploy an application to Kubernetes?"


@pytest.fixture
def sample_context():
    """Sample context for testing"""
    return """
    Kubernetes Deployment Guide:
    1. Create a deployment manifest
    2. Define containers and replicas
    3. Apply using kubectl apply -f deployment.yaml
    4. Monitor with kubectl get pods
    """
