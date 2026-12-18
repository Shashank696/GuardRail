
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import threads, moderation

app = FastAPI(
    title="GuardRail API",
    description="AI-powered comment moderation and security system",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {
        "message": "GuardRail API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "GuardRail"
    }

app.include_router(threads.router)
app.include_router(moderation.router)