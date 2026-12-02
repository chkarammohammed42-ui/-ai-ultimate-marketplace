
import os
import hmac
import hashlib
import json

from fastapi import FastAPI, Request, HTTPException
from pydantic import BaseModel

app = FastAPI(title="LatineDrop AI")

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "")


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "project": "LATINEDROP",
        "name": "LatineDrop AI",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(request: ChatRequest):
    return {
        "reply": "مرحبا بك في LatineDrop AI",
        "message": request.message
    }


@app.post("/webhook")
async def webhook(request: Request):
    body = await request.body()
    signature = request.headers.get("X-Webhook-Signature", "")

    if not WEBHOOK_SECRET:
        raise HTTPException(500, "Webhook secret not configured")

    expected = hmac.new(
        WEBHOOK_SECRET.encode(),
        body,
        hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(expected, signature):
        raise HTTPException(401, "Invalid signature")

    try:
        event = json.loads(body)
    except json.JSONDecodeError:
        raise HTTPException(400, "Invalid JSON")

    return {
        "received": True,
        "event": event.get("event", "unknown")
    }
