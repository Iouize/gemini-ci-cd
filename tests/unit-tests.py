import pytest
from unittest.mock import patch, Mock
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health_endpoint(client):
    """Test de l'endpoint /health."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}


@patch("app.app.model")
def test_generate_endpoint(mock_model, client):
    """Test de l'endpoint /generate."""
    mock_response = Mock()
    mock_response.text = "Ceci est une réponse générée."
    mock_model.generate_content.return_value = mock_response

    response = client.post(
        "/generate",
        json={"prompt": "Quelle est la capitale de la France?"},
    )

    assert response.status_code == 200
    assert response.json == {
        "prompt": "Quelle est la capitale de la France?",
        "response": "Ceci est une réponse générée.",
    }
    mock_model.generate_content.assert_called_once_with("Quelle est la capitale de la France?")
