from __future__ import annotations

import json
import uuid
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

from . import store

app = FastAPI(title="ORIGINE Core", version="0.1.0",
              description="Local data core for ORIGINE. No model inference is included.")


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


@app.on_event("startup")
def startup():
    store.initialize()


class InstanceInput(BaseModel):
    id: str = Field(pattern=r"^[a-z0-9_-]{2,40}$")
    display_name: str = Field(min_length=1, max_length=80)


class TextInput(BaseModel):
    content: str = Field(min_length=1, max_length=100000)
    provenance: str = Field(default="", max_length=2000)


class ConversationInput(BaseModel):
    kind: str = Field(pattern=r"^(founder_elia|founder_aria|shared|elia_aria)$")
    participants: dict[str, str]


class MessageInput(BaseModel):
    author_id: str = Field(min_length=1, max_length=80)
    content: str = Field(min_length=1, max_length=20000)


@app.get("/health")
def health():
    return {"status": "ok", "service": "ORIGINE Core"}


@app.post("/instances")
def create_instance(data: InstanceInput):
    if store.rows("SELECT id FROM instances WHERE id = ?", (data.id,)):
        raise HTTPException(409, "Instance already exists.")
    store.execute("INSERT INTO instances(id, display_name, created_at) VALUES (?, ?, ?)",
                  (data.id, data.display_name, now()))
    add_event(data.id, "instance.created", {"display_name": data.display_name}, "api")
    return {"id": data.id, "display_name": data.display_name, "status": "active"}


@app.get("/instances")
def list_instances():
    return {"instances": store.rows("SELECT * FROM instances ORDER BY created_at")}


@app.post("/instances/{instance_id}/identity")
def add_identity(instance_id: str, data: TextInput):
    require_instance(instance_id)
    version = store.rows(
        "SELECT COALESCE(MAX(version), 0) + 1 AS next FROM identity_versions WHERE instance_id = ?",
        (instance_id,))[0]["next"]
    store.execute(
        "INSERT INTO identity_versions(instance_id, version, created_at, content) VALUES (?, ?, ?, ?)",
        (instance_id, version, now(), data.content))
    add_event(instance_id, "identity.version.created", {"version": version}, data.provenance)
    return {"instance_id": instance_id, "version": version}


@app.get("/instances/{instance_id}/identity")
def get_identity(instance_id: str):
    require_instance(instance_id)
    items = store.rows(
        "SELECT version, created_at, content FROM identity_versions WHERE instance_id = ? ORDER BY version",
        (instance_id,))
    return {"instance_id": instance_id, "versions": items}


@app.post("/instances/{instance_id}/memory")
def add_memory(instance_id: str, data: TextInput):
    require_instance(instance_id)
    item_id = str(uuid.uuid4())
    store.execute(
        "INSERT INTO memory_items(id, instance_id, created_at, status, content, provenance) VALUES (?, ?, ?, 'active', ?, ?)",
        (item_id, instance_id, now(), data.content, data.provenance))
    add_event(instance_id, "memory.created", {"memory_id": item_id}, data.provenance)
    return {"id": item_id, "instance_id": instance_id, "status": "active"}


@app.get("/instances/{instance_id}/memory")
def list_memory(instance_id: str, status: str = Query(default="active")):
    require_instance(instance_id)
    return {"items": store.rows(
        "SELECT id, created_at, status, content, provenance FROM memory_items WHERE instance_id = ? AND status = ? ORDER BY created_at",
        (instance_id, status))}


@app.post("/conversations")
def create_conversation(data: ConversationInput):
    conversation_id = str(uuid.uuid4())
    allowed = {"founder", "elia", "aria"}
    if not data.participants or set(data.participants) - allowed:
        raise HTTPException(400, "Unknown participant.")
    if any(permission not in {"read", "write"} for permission in data.participants.values()):
        raise HTTPException(400, "Permission must be read or write.")
    if data.kind == "elia_aria" and data.participants.get("founder") not in (None, "read"):
        raise HTTPException(400, "Founder can only have read access to ELIA–ARIA conversation.")
    store.execute("INSERT INTO conversations(id, kind, created_at) VALUES (?, ?, ?)",
                  (conversation_id, data.kind, now()))
    for participant, permission in data.participants.items():
        store.execute(
            "INSERT INTO participants(conversation_id, participant_id, permission) VALUES (?, ?, ?)",
            (conversation_id, participant, permission))
    add_event("system", "conversation.created", {"conversation_id": conversation_id, "kind": data.kind}, "api")
    return {"id": conversation_id, "kind": data.kind}


@app.get("/conversations")
def list_conversations():
    return {"conversations": store.rows("SELECT * FROM conversations ORDER BY created_at")}


@app.post("/conversations/{conversation_id}/messages")
def post_message(conversation_id: str, data: MessageInput):
    conversation = store.rows("SELECT * FROM conversations WHERE id = ?", (conversation_id,))
    if not conversation:
        raise HTTPException(404, "Conversation not found.")
    participant = store.rows(
        "SELECT permission FROM participants WHERE conversation_id = ? AND participant_id = ?",
        (conversation_id, data.author_id))
    if not participant or participant[0]["permission"] != "write":
        raise HTTPException(403, "Participant does not have write permission.")
    message_id = str(uuid.uuid4())
    store.execute(
        "INSERT INTO messages(id, conversation_id, author_id, created_at, content) VALUES (?, ?, ?, ?, ?)",
        (message_id, conversation_id, data.author_id, now(), data.content))
    add_event(data.author_id, "message.created", {"message_id": message_id, "conversation_id": conversation_id}, "api")
    return {"id": message_id, "created_at": now()}


@app.get("/conversations/{conversation_id}/messages")
def get_messages(conversation_id: str, reader: str = Query(min_length=1, max_length=80)):
    conversation = store.rows("SELECT id FROM conversations WHERE id = ?", (conversation_id,))
    if not conversation:
        raise HTTPException(404, "Conversation not found.")
    participant = store.rows(
        "SELECT permission FROM participants WHERE conversation_id = ? AND participant_id = ?",
        (conversation_id, reader))
    if not participant:
        raise HTTPException(403, "Reader is not a participant.")
    return {"messages": store.rows(
        "SELECT id, author_id, created_at, content FROM messages WHERE conversation_id = ? ORDER BY created_at",
        (conversation_id,))}


@app.get("/events")
def list_events(limit: int = Query(default=100, ge=1, le=1000)):
    return {"events": store.rows(
        "SELECT * FROM events ORDER BY created_at DESC LIMIT ?", (limit,))}


def require_instance(instance_id: str):
    if not store.rows("SELECT id FROM instances WHERE id = ?", (instance_id,)):
        raise HTTPException(404, "Instance not found.")


def add_event(actor: str, event_type: str, payload: dict, provenance: str):
    store.execute(
        "INSERT INTO events(id, created_at, actor, event_type, payload, provenance) VALUES (?, ?, ?, ?, ?, ?)",
        (str(uuid.uuid4()), now(), actor, event_type,
         json.dumps(payload, ensure_ascii=False), provenance))
