"""Service layer for refund operations."""

from __future__ import annotations

import uuid
from datetime import datetime

from data.customers import REFUND_REQUESTS


def create_refund_request(
    order_id: str,
    customer_id: str,
    amount: float,
    status: str,
    reason: str,
    policy_sections: list[str],
    agent_notes: str,
) -> dict:
    record = {
        "refund_id": f"REF-{uuid.uuid4().hex[:8].upper()}",
        "order_id": order_id,
        "customer_id": customer_id,
        "amount": amount,
        "status": status,
        "reason": reason,
        "policy_sections_cited": policy_sections,
        "agent_notes": agent_notes,
        "created_at": datetime.utcnow().isoformat(),
    }
    REFUND_REQUESTS.append(record)
    return record


def get_all_refund_requests() -> list[dict]:
    return list(REFUND_REQUESTS)
