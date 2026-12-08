from __future__ import annotations

import hmac
import json
import os
import shutil
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, Header, HTTPException, Query
from pydantic import BaseModel, Field

load_dotenv()
HOST = os.getenv("ORIGINE_BRIDGE_HOST", "127.0.0.1")
PORT = int(os.getenv("ORIGINE_BRIDGE_PORT", "8765"))
WORKSPACE = Path(os.getenv("ORIGINE_WORKSPACE", "./workspace")).expanduser().resolve()
TOKEN = os.getenv("ORIGINE_BRIDGE_TOKEN", "")
MAX_FILE_BYTES = int(os.getenv("ORIGINE_MAX_FILE_BYTES", "1048576"))
AUDIT_LOG = Path(os.getenv("ORIGINE_AUDIT_LOG", "./data/audit.jsonl")).expanduser()
BACKUP_DIR = Path("./backups")

app = FastAPI(title="ORIGINE Bridge", version="0.1.0",
              description="Local workspace-scoped file API. No arbitrary command execution.")


class WriteRequest(BaseModel):
    path: str = Field(min_length=1, max_length=500)
    content: str
    overwrite: bool = False


class EditRequest(BaseModel):
    path: str = Field(min_length=1, max_length=500)
    content: str


def require_token(authorization: str | None = Header(default=None)) -> None:
    if not TOKEN or TOKEN == "REPLACE_WITH_A_LONG_RANDOM_SECRET":
        raise HTTPException(status_code=503, detail="Bridge token is not configured.")
    if authorization is None or not hmac.compare_digest(authorization, f"Bearer {TOKEN}"):
        raise HTTPException(status_code=401, detail="Invalid or missing bearer token.")


def resolve_workspace_path(relative: str) -> Path:
    normalized = relative.replace("\\", "/")
    candidate = Path(normalized)
    if candidate.is_absolute() or ".." in candidate.parts:
        raise HTTPException(status_code=400, detail="Path must be relative and cannot contain '..'.")
    if not WORKSPACE.exists() or not WORKSPACE.is_dir():
        raise HTTPException(status_code=503, detail="Workspace directory does not exist.")
    target = (WORKSPACE / candidate).resolve(strict=False)
    try:
        target.relative_to(WORKSPACE)
    except ValueError as exc:
        raise HTTPException(status_code=403, detail="Path escapes workspace.") from exc
    current = WORKSPACE
    for part in candidate.parts:
        current = current / part
        if current.exists() and current.is_symlink():
            raise HTTPException(status_code=403, detail="Symbolic links are not allowed.")
    return target


def audit(action: str, relative_path: str | None, outcome: str) -> None:
    AUDIT_LOG.parent.mkdir(parents=True, exist_ok=True)
    record = {"id": str(uuid.uuid4()),
              "timestamp_utc": datetime.now(timezone.utc).isoformat(),
              "action": action, "path": relative_path, "outcome": outcome}
    with AUDIT_LOG.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def create_backup_file(source: Path, relative: str) -> Path:
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    safe_name = relative.replace("/", "__").replace("\\", "__")
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    destination = BACKUP_DIR / f"{stamp}_{safe_name}_{uuid.uuid4().hex[:8]}.bak"
    shutil.copy2(source, destination)
    return destination


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "ORIGINE Bridge"}


@app.get("/files", dependencies=[Depends(require_token)])
def list_files(path: str = Query(default="", max_length=500)) -> dict[str, Any]:
    folder = WORKSPACE if not path else resolve_workspace_path(path)
    if not folder.exists() or not folder.is_dir():
        raise HTTPException(status_code=404, detail="Directory not found.")
    entries = []
    for item in sorted(folder.iterdir(), key=lambda p: p.name.lower()):
        if item.is_symlink():
            continue
        entries.append({"name": item.name, "type": "directory" if item.is_dir() else "file",
                        "size": item.stat().st_size if item.is_file() else None})
    audit("list", path or ".", "success")
    return {"path": path or ".", "entries": entries}


@app.get("/files/read", dependencies=[Depends(require_token)])
def read_file(path: str = Query(min_length=1, max_length=500)) -> dict[str, str]:
    target = resolve_workspace_path(path)
    if not target.exists() or not target.is_file():
        raise HTTPException(status_code=404, detail="File not found.")
    if target.stat().st_size > MAX_FILE_BYTES:
        raise HTTPException(status_code=413, detail="File exceeds configured size limit.")
    try:
        content = target.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise HTTPException(status_code=415, detail="Only UTF-8 text files are supported.") from exc
    audit("read", path, "success")
    return {"path": path, "content": content}


@app.post("/files/write", dependencies=[Depends(require_token)])
def write_file(request: WriteRequest) -> dict[str, str]:
    target = resolve_workspace_path(request.path)
    encoded = request.content.encode("utf-8")
    if len(encoded) > MAX_FILE_BYTES:
        raise HTTPException(status_code=413, detail="Content exceeds configured size limit.")
    if target.exists() and not request.overwrite:
        raise HTTPException(status_code=409, detail="File exists; set overwrite=true explicitly.")
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_name(target.name + ".origine-tmp")
    temporary.write_bytes(encoded)
    temporary.replace(target)
    audit("write", request.path, "success")
    return {"status": "written", "path": request.path}


@app.put("/files/edit", dependencies=[Depends(require_token)])
def edit_file(request: EditRequest) -> dict[str, str]:
    target = resolve_workspace_path(request.path)
    if not target.exists() or not target.is_file():
        raise HTTPException(status_code=404, detail="File not found.")
    encoded = request.content.encode("utf-8")
    if len(encoded) > MAX_FILE_BYTES:
        raise HTTPException(status_code=413, detail="Content exceeds configured size limit.")
    backup = create_backup_file(target, request.path)
    temporary = target.with_name(target.name + ".origine-tmp")
    temporary.write_bytes(encoded)
    temporary.replace(target)
    audit("edit", request.path, "success")
    return {"status": "updated", "path": request.path, "backup": str(backup)}


@app.post("/backups/create", dependencies=[Depends(require_token)])
def create_backup() -> dict[str, str]:
    if not WORKSPACE.exists():
        raise HTTPException(status_code=503, detail="Workspace directory does not exist.")
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    archive = shutil.make_archive(str(BACKUP_DIR / f"workspace_{stamp}"), "zip", WORKSPACE)
    audit("backup", ".", "success")
    return {"status": "created", "archive": archive}


@app.get("/logs", dependencies=[Depends(require_token)])
def get_logs(limit: int = Query(default=100, ge=1, le=1000)) -> dict[str, Any]:
    if not AUDIT_LOG.exists():
        return {"entries": []}
    entries = []
    for line in AUDIT_LOG.read_text(encoding="utf-8").splitlines()[-limit:]:
        try:
            entries.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return {"entries": entries}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=HOST, port=PORT)
