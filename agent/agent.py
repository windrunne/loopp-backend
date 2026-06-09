"""Core agent loop using OpenAI streaming function-calling.

The agent enforces the corporate refund policy as the sole source of truth.
It maintains per-session conversation history and structured reasoning logs.
Each turn yields Server-Sent Events so the frontend can render tokens in real time.
"""

from __future__ import annotations

import json
import os
from typing import Any, AsyncGenerator

from openai import OpenAI

from agent.tools import TOOL_SCHEMAS, execute_tool
from constants.policy import MAX_TOOL_ROUNDS
from constants.prompts import SYSTEM_PROMPT
from models.schemas import ReasoningStep
from utils.sse import sse_frame


class AgentSession:
    """Manages a single customer conversation with streaming tool-calling loop."""

    def __init__(self, session_id: str, customer_id: str):
        self.session_id = session_id
        self.customer_id = customer_id
        self.messages: list[dict[str, Any]] = [
            {"role": "system", "content": SYSTEM_PROMPT},
        ]
        self.reasoning_steps: list[ReasoningStep] = []
        self.refund_outcome: str | None = None
        self._step_counter = 0

    def _log(self, action: str, detail: str) -> ReasoningStep:
        self._step_counter += 1
        step = ReasoningStep(step=self._step_counter, action=action, detail=detail)
        self.reasoning_steps.append(step)
        return step

    async def handle_message_stream(self, user_message: str) -> AsyncGenerator[str, None]:
        """Async generator that yields SSE-formatted strings."""
        self.messages.append({"role": "user", "content": user_message})
        step = self._log("user_message", user_message)
        yield sse_frame("reasoning", step.model_dump())

        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

        for _ in range(MAX_TOOL_ROUNDS):
            stream = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=self.messages,
                tools=TOOL_SCHEMAS,
                tool_choice="auto",
                temperature=0.2,
                stream=True,
            )

            collected_content = ""
            collected_tool_calls: dict[int, dict] = {}
            finish_reason = None

            for chunk in stream:
                delta = chunk.choices[0].delta if chunk.choices else None
                if not delta:
                    continue

                if chunk.choices[0].finish_reason:
                    finish_reason = chunk.choices[0].finish_reason

                if delta.content:
                    collected_content += delta.content
                    yield sse_frame("token", {"content": delta.content})

                if delta.tool_calls:
                    for tc_delta in delta.tool_calls:
                        idx = tc_delta.index
                        if idx not in collected_tool_calls:
                            collected_tool_calls[idx] = {
                                "id": tc_delta.id or "",
                                "function": {"name": "", "arguments": ""},
                            }
                        entry = collected_tool_calls[idx]
                        if tc_delta.id:
                            entry["id"] = tc_delta.id
                        if tc_delta.function:
                            if tc_delta.function.name:
                                entry["function"]["name"] += tc_delta.function.name
                            if tc_delta.function.arguments:
                                entry["function"]["arguments"] += tc_delta.function.arguments

            if collected_tool_calls:
                tool_calls_list = [
                    {
                        "id": collected_tool_calls[i]["id"],
                        "type": "function",
                        "function": collected_tool_calls[i]["function"],
                    }
                    for i in sorted(collected_tool_calls.keys())
                ]
                self.messages.append({
                    "role": "assistant",
                    "content": collected_content or None,
                    "tool_calls": tool_calls_list,
                })

                for tc in tool_calls_list:
                    fn_name = tc["function"]["name"]
                    fn_args_str = tc["function"]["arguments"]
                    fn_args = json.loads(fn_args_str) if fn_args_str else {}

                    step = self._log("tool_call", f"{fn_name}({json.dumps(fn_args)})")
                    yield sse_frame("reasoning", step.model_dump())

                    result = execute_tool(fn_name, fn_args)

                    step = self._log("tool_result", f"{fn_name} → {result[:500]}")
                    yield sse_frame("reasoning", step.model_dump())

                    if fn_name == "process_refund":
                        parsed = json.loads(result)
                        self.refund_outcome = parsed.get("status", "unknown")

                    self.messages.append({
                        "role": "tool",
                        "tool_call_id": tc["id"],
                        "content": result,
                    })

                continue

            if collected_content:
                self.messages.append({"role": "assistant", "content": collected_content})
                step = self._log("assistant_reply", collected_content[:300])
                yield sse_frame("reasoning", step.model_dump())

            yield sse_frame("done", {"session_id": self.session_id})
            return

        fallback = (
            "I apologize, but I'm having trouble processing your request right now. "
            "Please try again or contact us at support@acme.com."
        )
        self._log("error", "Exceeded maximum tool-calling rounds")
        yield sse_frame("token", {"content": fallback})
        yield sse_frame("done", {"session_id": self.session_id})

    def get_log(self) -> dict:
        return {
            "session_id": self.session_id,
            "customer_id": self.customer_id,
            "messages": [
                m if isinstance(m, dict) else m
                for m in self.messages
                if (m if isinstance(m, dict) else m).get("role") != "system"
            ],
            "reasoning_steps": [s.model_dump() for s in self.reasoning_steps],
            "refund_outcome": self.refund_outcome,
        }
