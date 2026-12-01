"""Basic API tests — run with pytest."""
import pytest
from unittest.mock import MagicMock, patch


@pytest.fixture
def client():
    with patch("pymongo.MongoClient") as mock_mongo:
        mock_db = MagicMock()
        mock_mongo.return_value.__getitem__.return_value = mock_db
        mock_collection = MagicMock()
        mock_db.__getitem__.return_value = mock_collection
        mock_collection.find.return_value = []
        from fastapi.testclient import TestClient
        import sys, os
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))
        from main import app
        yield TestClient(app)


def test_root(client):
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_list_notes_empty(client):
    r = client.get("/notes")
    assert r.status_code == 200
    assert isinstance(r.json(), list)
