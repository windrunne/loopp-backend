"""Service layer for managing agent sessions."""

from __future__ import annotations

from agent.agent import AgentSession

_sessions: dict[str, AgentSession] = {}


def get_or_create_session(session_id: str, customer_id: str) -> AgentSession:
    if session_id not in _sessions:
        _sessions[session_id] = AgentSession(session_id, customer_id)
    return _sessions[session_id]


def get_session(session_id: str) -> AgentSession | None:
    return _sessions.get(session_id)


def get_all_sessions() -> list[AgentSession]:
    return list(_sessions.values())
