import os
from datetime import datetime, timezone
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()
_client = None

def get_collection():
    global _client
    uri = os.getenv("MONGODB_URI", "").strip()
    if not uri:
        return None
    if _client is None:
        _client = MongoClient(uri, serverSelectionTimeoutMS=1500)
    return _client["debatepulse"]["analyses"]

def save_analysis(text, result):
    col = get_collection()
    if col is None:
        return False
    col.insert_one({"text": text, "result": result, "created_at": datetime.now(timezone.utc)})
    return True

def list_analyses(limit=15):
    col = get_collection()
    if col is None:
        return None
    docs = list(col.find({}, {"_id": 0}).sort("created_at", -1).limit(limit))
    for doc in docs:
        doc["created_at"] = doc["created_at"].isoformat()
    return docs
