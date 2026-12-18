
from fastapi import APIRouter, HTTPException
from datetime import datetime, timezone
from bson import ObjectId

from database import threads_collection
from models.schemas import ThreadCreate

from services.moderator import moderate_comment
from services.rate_limiter import check_rate_limit
from models.schemas import CommentCreate
from database import comments_collection

router = APIRouter(prefix="/threads", tags=["Threads"])


@router.post("/")
def create_thread(thread: ThreadCreate):
    thread_data = {
        "title": thread.title,
        "author": thread.author,
        "created_at": datetime.now(timezone.utc)
    }

    result = threads_collection.insert_one(thread_data)

    return {
        "id": str(result.inserted_id),
        "title": thread_data["title"],
        "author": thread_data["author"],
        "created_at": thread_data["created_at"]
    }


@router.get("/")
def get_threads():
    threads = []

    for thread in threads_collection.find().sort("created_at", -1):
        threads.append({
            "id": str(thread["_id"]),
            "title": thread["title"],
            "author": thread["author"],
            "created_at": thread["created_at"]
        })

    return threads


@router.post("/{thread_id}/comments")
def create_comment(thread_id: str, comment: CommentCreate):
    if not ObjectId.is_valid(thread_id):
        raise HTTPException(status_code=400, detail="Invalid thread ID")

    thread = threads_collection.find_one({"_id": ObjectId(thread_id)})

    if not thread:
        raise HTTPException(status_code=404, detail="Thread not found")

    check_rate_limit(comment.author)

    moderation_result = moderate_comment(comment.text)

    comment_data = {
        "thread_id": thread_id,
        "author": comment.author,
        "sanitized_text": moderation_result["sanitized_text"],
        "pii_detected": moderation_result["pii_detected"],
        "pii_types": moderation_result["pii_types"],
        "toxicity_scores": moderation_result["toxicity_scores"],
        "max_score": moderation_result["max_score"],
        "status": moderation_result["status"],
        "created_at": datetime.now(timezone.utc)
    }

    result = comments_collection.insert_one(comment_data)

    return {
    "id": str(result.inserted_id),
    "thread_id": comment_data["thread_id"],
    "author": comment_data["author"],
    "sanitized_text": comment_data["sanitized_text"],
    "pii_detected": comment_data["pii_detected"],
    "pii_types": comment_data["pii_types"],
    "toxicity_scores": comment_data["toxicity_scores"],
    "max_score": comment_data["max_score"],
    "status": comment_data["status"],
    "created_at": comment_data["created_at"]
}


@router.get("/{thread_id}/comments")
def get_comments(thread_id: str):
    if not ObjectId.is_valid(thread_id):
        raise HTTPException(status_code=400, detail="Invalid thread ID")

    thread = threads_collection.find_one({"_id": ObjectId(thread_id)})

    if not thread:
        raise HTTPException(status_code=404, detail="Thread not found")

    comments = []

    for comment in comments_collection.find({"thread_id": thread_id,"status": "PUBLISHED"}).sort("created_at", 1):
        comments.append({
            "id": str(comment["_id"]),
            "thread_id": comment["thread_id"],
            "author": comment["author"],
            "sanitized_text": comment["sanitized_text"],
            "pii_detected": comment["pii_detected"],
            "pii_types": comment["pii_types"],
            "toxicity_scores": comment["toxicity_scores"],
            "max_score": comment["max_score"],
            "status": comment["status"],
            "created_at": comment["created_at"]
        })

    return comments

