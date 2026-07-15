from fastapi import APIRouter
from pydantic import BaseModel

from app.agents.agent import crm_agent
from app.services.ai_extractor import extract_interaction
from app.services.intent_classifier import classify_intent

router = APIRouter(
    prefix="/ai",
    tags=["AI Chat"]
)


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
def chat(request: ChatRequest):

    response = crm_agent.run(request.message)

    return {
        "response": response
    }