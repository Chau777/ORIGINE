import os
from pathlib import Path

os.environ["ORIGINE_BRIDGE_TOKEN"] = "test-token"
os.environ["ORIGINE_WORKSPACE"] = str(Path(__file__).parent / "workspace")
os.environ["ORIGINE_AUDIT_LOG"] = str(Path(__file__).parent / "tmp" / "audit.jsonl")

from fastapi.testclient import TestClient
import pytest
from app.main import app

client = TestClient(app)
AUTH = {"Authorization": "Bearer test-token"}


@pytest.fixture(autouse=True)
def workspace(tmp_path):
    import app.main as main
    main.WORKSPACE = tmp_path
    main.AUDIT_LOG = tmp_path.parent / "audit-test.jsonl"
    main.BACKUP_DIR = tmp_path.parent / "backups-test"
    yield tmp_path
    if main.AUDIT_LOG.exists():
        main.AUDIT_LOG.unlink()
    if main.BACKUP_DIR.exists():
        import shutil
        shutil.rmtree(main.BACKUP_DIR)


def test_health_is_public():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_file_endpoints_require_token():
    assert client.get("/files").status_code == 401
    assert client.post("/files/write", json={"path": "a.txt", "content": "x"}).status_code == 401


def test_write_read_edit_and_backup(workspace):
    response = client.post("/files/write", headers=AUTH,
                           json={"path": "notes/a.txt", "content": "first"})
    assert response.status_code == 200
    read = client.get("/files/read", headers=AUTH, params={"path": "notes/a.txt"})
    assert read.json()["content"] == "first"
    edit = client.put("/files/edit", headers=AUTH,
                      json={"path": "notes/a.txt", "content": "second"})
    assert edit.status_code == 200
    assert Path(edit.json()["backup"]).exists()
    assert client.get("/files/read", headers=AUTH,
                      params={"path": "notes/a.txt"}).json()["content"] == "second"


def test_path_traversal_is_rejected():
    response = client.get("/files/read", headers=AUTH, params={"path": "../outside.txt"})
    assert response.status_code == 400


def test_existing_file_requires_explicit_overwrite(workspace):
    client.post("/files/write", headers=AUTH, json={"path": "a.txt", "content": "one"})
    response = client.post("/files/write", headers=AUTH, json={"path": "a.txt", "content": "two"})
    assert response.status_code == 409
