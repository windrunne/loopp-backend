from __future__ import annotations

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    session_id: str = Field(..., description="Unique chat session identifier")
    customer_id: str = Field(..., description="Authenticated customer ID")
    message: str = Field(..., min_length=1, description="Customer message")


class ToolCall(BaseModel):
    tool: str
    input: dict
    output: str


class ChatResponse(BaseModel):
    session_id: str
    reply: str
    reasoning_log: list[ReasoningStep] = []


class ReasoningStep(BaseModel):
    step: int
    action: str
    detail: str


ChatResponse.model_rebuild()


class RefundRecord(BaseModel):
    refund_id: str
    order_id: str
    customer_id: str
    amount: float
    status: str
    reason: str
    policy_sections_cited: list[str]
    agent_notes: str
    created_at: str


class SessionLog(BaseModel):
    session_id: str
    customer_id: str
    messages: list[dict]
    reasoning_steps: list[ReasoningStep]
    refund_outcome: str | None = None
