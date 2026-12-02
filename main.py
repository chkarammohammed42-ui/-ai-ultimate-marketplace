
import os
import secrets

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field


app = FastAPI(
    title="LATINEDROP AI",
    version="1.1.0"
)


# Store security settings
STORE_ID = os.getenv("LATINEDROP_STORE_ID")
AGENT_TOKEN = os.getenv("LATINEDROP_AGENT_TOKEN")


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=5000)


def verify_store_access(token: str | None):
    if not STORE_ID or not AGENT_TOKEN:
        raise HTTPException(
            status_code=503,
            detail="Store security is not configured"
        )

    if not token or not secrets.compare_digest(
        token, AGENT_TOKEN
    ):
        raise HTTPException(
            status_code=401,
            detail="Unauthorized store access"
        )

    return STORE_ID


@app.get("/")
def home():
    return {
        "project": "LATINEDROP",
        "status": "online",
        "security": "enabled"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "project": "LATINEDROP"
    }


@app.post("/chat")
def chat(
    request: ChatRequest,
    x_store_token: str | None = Header(default=None)
):
    store_id = verify_store_access(x_store_token)

    return {
        "project": "LATINEDROP",
        "store_id": store_id,
        "message": request.message,
        "status": "received",
        "access": "authorized"
    }
