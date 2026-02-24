"""Chat / AI endpoints."""
from fastapi import APIRouter, HTTPException

from app.models.requests import ChatRequest
from app.models.response import ChatResponse
from app.services.ai import get_ai_reply

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest):
    reply, model = get_ai_reply(request.message)
    return ChatResponse(reply=reply, model=model)
