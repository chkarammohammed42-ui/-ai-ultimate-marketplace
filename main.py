
from fastapi import FastAPI
from pydantic import BaseModel
from agent import LatinDropAgent

app = FastAPI(
    title="LATINEDROP AI",
    description="Official LATINEDROP AI Assistant"
)

agent = LatinDropAgent()

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {
        "project": "LATINEDROP",
        "assistant": "LATINEDROP AI",
        "status": "running"
    }

@app.post("/chat")
def chat(request: ChatRequest):
    response = agent.respond(request.message)
    return {
        "assistant": "LATINEDROP AI",
        "reply": response
    }
  
