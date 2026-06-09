"""Controller for admin dashboard request handling."""

from __future__ import annotations

from services import customer_service, order_service, refund_service
from services.session_service import get_all_sessions, get_session


async def list_sessions() -> list[dict]:
    return [
        {
            "session_id": s.session_id,
            "customer_id": s.customer_id,
            "message_count": len(
                [m for m in s.messages if isinstance(m, dict) and m.get("role") in ("user", "assistant")]
            ),
            "refund_outcome": s.refund_outcome,
            "step_count": len(s.reasoning_steps),
        }
        for s in get_all_sessions()
    ]


async def get_session_detail(session_id: str) -> dict:
    session = get_session(session_id)
    if session is None:
        return {"error": "Session not found"}
    return session.get_log()


async def list_refunds() -> list[dict]:
    return refund_service.get_all_refund_requests()


async def list_customers() -> list[dict]:
    return customer_service.get_all_customers()


async def customer_orders(customer_id: str) -> list[dict]:
    return order_service.get_orders_for_customer(customer_id)


async def list_orders() -> list[dict]:
    return order_service.get_all_orders()
