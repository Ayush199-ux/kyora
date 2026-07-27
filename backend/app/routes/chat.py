from fastapi import APIRouter

from app.models.chat_models import ChatRequest, ChatResponse
from app.services.ai_manager import AIManager

router = APIRouter()

ai_manager = AIManager()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    reply = ai_manager.generate_response(request.message)

    return ChatResponse(reply=reply)