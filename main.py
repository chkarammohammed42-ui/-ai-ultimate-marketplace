
from fastapi import FastAPI
from pydantic import BaseModel, Field

print("LATINEDROP MAIN FILE LOADED")

app = FastAPI(
    title="LATINEDROP AI",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)


@app.get("/")
def home():
    return {
        "project": "LATINEDROP",
        "status": "online",
        "message": "LATINEDROP AI is running"
    }


@app.post("/chat")
def chat(request: ChatRequest):
    return {
        "project": "LATINEDROP",
        "message": request.message,
        "status": "received"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "project": "LATINEDROP"
    }
