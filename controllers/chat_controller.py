"""Controller for chat-related request handling."""

from __future__ import annotations

from fastapi import HTTPException
from fastapi.responses import StreamingResponse

from models.schemas import ChatRequest
from services.session_service import get_or_create_session


async def handle_chat_stream(req: ChatRequest) -> StreamingResponse:
    session = get_or_create_session(req.session_id, req.customer_id)

    if session.customer_id != req.customer_id:
        raise HTTPException(
            status_code=400,
            detail="Session customer_id mismatch",
        )

    return StreamingResponse(
        session.handle_message_stream(req.message),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )
