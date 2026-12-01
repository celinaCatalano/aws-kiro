from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pymongo import MongoClient
from bson import ObjectId
import os

app = FastAPI(title="aws-kiro API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

MONGO_URI = os.environ.get("MONGODB_URI", "mongodb://localhost:27017")
client = MongoClient(MONGO_URI)
db = client["aws_kiro"]
notes = db["notes"]


class Note(BaseModel):
    title: str
    content: str


def serialize(doc) -> dict:
    doc["id"] = str(doc.pop("_id"))
    return doc


@app.get("/")
def root():
    return {"status": "ok", "message": "aws-kiro API running"}


@app.get("/notes")
def list_notes():
    return [serialize(n) for n in notes.find()]


@app.post("/notes", status_code=201)
def create_note(note: Note):
    result = notes.insert_one(note.model_dump())
    created = notes.find_one({"_id": result.inserted_id})
    return serialize(created)


@app.delete("/notes/{note_id}")
def delete_note(note_id: str):
    result = notes.delete_one({"_id": ObjectId(note_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Note not found")
    return {"deleted": note_id}
