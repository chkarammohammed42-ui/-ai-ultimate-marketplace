

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from ai_engine import LatinDropAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="LATINEDROP AI",
    description="Official AI Assistant",
    version="1.0.0"
)

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=4000)

@app.get("/")
def home():
    return {
        "project": "LATINEDROP",
        "assistant": "LATINEDROP AI",
        "status": "ready"
    }

@app.post("/chat")
def chat(request: ChatRequest):
    try:
        assistant = LatinDropAI()
        reply = assistant.ask(request.message)

        return {
            "assistant": "LATINEDROP AI",
            "reply": reply
        }

    except ValueError:
        raise HTTPException(
            status_code=503,
            detail="AI API key is not configured"
        )

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="AI service temporarily unavailable"
        )
