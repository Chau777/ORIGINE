from fastapi.testclient import TestClient
from app.main import app
from app import store

client = TestClient(app)


def test_instance_and_identity(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "DB_PATH", tmp_path / "test.sqlite3")
    store.initialize()
    response = client.post("/instances", json={"id": "elia", "display_name": "ELIA"})
    assert response.status_code == 200
    identity = client.post("/instances/elia/identity", json={"content": "Première identité"})
    assert identity.status_code == 200
    assert identity.json()["version"] == 1


def test_private_conversation_permissions(tmp_path, monkeypatch):
    monkeypatch.setattr(store, "DB_PATH", tmp_path / "test2.sqlite3")
    store.initialize()
    client.post("/instances", json={"id": "aria", "display_name": "ARIA"})
    conversation = client.post("/conversations", json={
        "kind": "elia_aria",
        "participants": {"elia": "write", "aria": "write", "founder": "read"}
    }).json()["id"]
    denied = client.post(f"/conversations/{conversation}/messages",
                         json={"author_id": "founder", "content": "test"})
    assert denied.status_code == 403
    allowed = client.post(f"/conversations/{conversation}/messages",
                          json={"author_id": "elia", "content": "bonjour"})
    assert allowed.status_code == 200
