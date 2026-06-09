from __future__ import annotations

from fastapi import APIRouter

from controllers.chat_controller import handle_chat_stream
from models.schemas import ChatRequest

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("/stream")
async def chat_stream(req: ChatRequest):
    return await handle_chat_stream(req)
