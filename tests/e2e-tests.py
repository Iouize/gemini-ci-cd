import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_e2e_workflow(client):
    """
    Test E2E simulé : Vérifie qu'on peut enchainer Health -> Home
    Note: Pour un vrai E2E avec appel Gemini, il faudrait mocker genai.GenerativeModel.generate_content
    """
    health = client.get("/health")
    assert health.status_code == 200

    home = client.get("/")
    assert home.status_code == 200
    assert b"<html" in home.data  # Vérifie que la page HTML est servie
    assert b"Chat with Gemini" in home.data  # Vérifie que le contenu attendu est présent
