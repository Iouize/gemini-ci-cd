import pytest
from unittest.mock import patch, Mock
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.app import app


@pytest.fixture
def client():
    """Fixture pour créer un client de test Flask."""
    with patch.dict(os.environ, {'GOOGLE_API_KEY': 'fake-api-key-for-testing'}):
        from app import app
        app.config['TESTING'] = True
        with app.test_client() as client:
            yield client


def test_health_endpoint(client):
    """Test de l'endpoint /health."""
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json == {"status": "ok"}
