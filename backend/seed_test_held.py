from datetime import datetime, timezone
from bson import ObjectId

from database import comments_collection

thread_id = "6b2508456535e95ffa3b504d"

test_comment = {
    "thread_id": thread_id,
    "author": "TestModerator",
    "sanitized_text": "Synthetic moderation queue test",
    "pii_detected": False,
    "pii_types": [],
    "toxicity_scores": {
        "toxic": 0.55,
        "severe_toxic": 0.01,
        "obscene": 0.02,
        "threat": 0.01,
        "insult": 0.50,
        "identity_hate": 0.01
    },
    "max_score": 0.55,
    "status": "HELD",
    "test_record": True,
    "created_at": datetime.now(timezone.utc)
}

result = comments_collection.insert_one(test_comment)

print("Synthetic HELD comment created:", result.inserted_id)