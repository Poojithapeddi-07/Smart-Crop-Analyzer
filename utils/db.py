import os
from pymongo import MongoClient

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("MONGO_DB", "smart_crop_analyzer")

_client = None

def get_db():
    global _client
    if _client is None:
        _client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    return _client[DB_NAME]


def insert(collection, payload):
    try:
        db = get_db()
        return db[collection].insert_one(payload).inserted_id
    except Exception:
        return None


def find(collection, filter_query=None, limit=100):
    db = get_db()
    return list(db[collection].find(filter_query or {}).limit(limit))


def count(collection, filter_query=None):
    db = get_db()
    return db[collection].count_documents(filter_query or {})
