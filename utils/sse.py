"""Server-Sent Events formatting utilities."""

from __future__ import annotations

import json
from typing import Any


def sse_frame(event: str, data: Any) -> str:
    """Format a single SSE frame."""
    payload = json.dumps(data) if not isinstance(data, str) else data
    return f"event: {event}\ndata: {payload}\n\n"
