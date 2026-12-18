import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")

client = MongoClient(
    MONGODB_URL,
    serverSelectionTimeoutMS=5000
)

database = client["guardrail_db"]

threads_collection = database["threads"]
comments_collection = database["comments"]
