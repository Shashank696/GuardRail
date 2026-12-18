
from fastapi import APIRouter, HTTPException
from bson import ObjectId
from datetime import datetime, timezone

from database import comments_collection
from models.schemas import ModerationDecision

router = APIRouter(prefix="/moderation", tags=["Moderation"])


@router.get("/queue")
def get_moderation_queue():
    comments = []

    for comment in comments_collection.find({"status": "HELD"}):
        comments.append({
            "id": str(comment["_id"]),
            "thread_id": comment["thread_id"],
            "author": comment["author"],
            "sanitized_text": comment["sanitized_text"],
            "toxicity_scores": comment["toxicity_scores"],
            "max_score": comment["max_score"],
            "status": comment["status"]
        })

    return comments


@router.post("/{comment_id}/decide")
def decide_moderation(comment_id: str, decision: ModerationDecision):
    if not ObjectId.is_valid(comment_id):
        raise HTTPException(status_code=400, detail="Invalid comment ID")

    comment = comments_collection.find_one({"_id": ObjectId(comment_id)})

    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")

    if comment["status"] != "HELD":
        raise HTTPException(
            status_code=400,
            detail="Only HELD comments can be reviewed"
        )

    comments_collection.update_one(
        {"_id": ObjectId(comment_id)},
        {
            "$set": {
                "status": decision.decision,
                "moderator_reason": decision.reason,
                "reviewed_at": datetime.now(timezone.utc)
            }
        }
    )

    return {
        "message": "Moderation decision saved",
        "comment_id": comment_id,
        "status": decision.decision
    }


@router.get("/stats")
def get_moderation_stats():
    stats = {
        "PUBLISHED": 0,
        "HELD": 0,
        "BLOCKED": 0
    }

    for comment in comments_collection.find({}, {"status": 1}):
        status = comment.get("status")

        if status in stats:
            stats[status] += 1

    stats["total"] = sum(stats.values())

    return stats
