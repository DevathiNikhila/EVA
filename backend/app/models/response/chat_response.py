from pydantic import BaseModel


class ChatResponse(BaseModel):
    """Response from chat endpoint."""

    reply: str
    id: str