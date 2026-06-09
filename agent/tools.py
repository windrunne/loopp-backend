"""Tool definitions exposed to the LLM via function-calling."""

from __future__ import annotations

import json

from constants.policy import REFUND_POLICY
from services import customer_service, order_service, refund_service

TOOL_SCHEMAS: list[dict] = [
    {
        "type": "function",
        "function": {
            "name": "lookup_customer",
            "description": "Retrieve a customer profile by customer ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "customer_id": {"type": "string", "description": "e.g. CUST-001"},
                },
                "required": ["customer_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "lookup_customer_by_email",
            "description": "Retrieve a customer profile by email address.",
            "parameters": {
                "type": "object",
                "properties": {
                    "email": {"type": "string"},
                },
                "required": ["email"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_orders",
            "description": "Get all orders for a given customer.",
            "parameters": {
                "type": "object",
                "properties": {
                    "customer_id": {"type": "string"},
                },
                "required": ["customer_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "lookup_order",
            "description": "Get details of a single order by order ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "e.g. ORD-10001"},
                },
                "required": ["order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "check_refund_eligibility",
            "description": (
                "Run a comprehensive eligibility check on an order. "
                "Returns whether it is within the return window, whether it "
                "contains final-sale or non-refundable items, the refund amount, "
                "whether escalation to a human is required, and any duplicate-order info."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string"},
                },
                "required": ["order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_refund_policy",
            "description": "Retrieve the full corporate refund policy document.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "process_refund",
            "description": (
                "Create and record a refund decision (approved, denied, or escalated). "
                "Only call this after verifying eligibility."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string"},
                    "customer_id": {"type": "string"},
                    "amount": {"type": "number"},
                    "status": {
                        "type": "string",
                        "enum": ["approved", "denied", "escalated"],
                    },
                    "reason": {"type": "string"},
                    "policy_sections": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Policy section numbers that apply, e.g. ['2.1', '3.2']",
                    },
                    "agent_notes": {"type": "string"},
                },
                "required": [
                    "order_id",
                    "customer_id",
                    "amount",
                    "status",
                    "reason",
                    "policy_sections",
                    "agent_notes",
                ],
            },
        },
    },
]


def execute_tool(name: str, arguments: dict) -> str:
    """Dispatch a tool call and return a JSON string result."""

    if name == "lookup_customer":
        result = customer_service.lookup_customer(arguments["customer_id"])
        if result is None:
            return json.dumps({"error": "Customer not found"})
        return json.dumps(result)

    if name == "lookup_customer_by_email":
        result = customer_service.lookup_customer_by_email(arguments["email"])
        if result is None:
            return json.dumps({"error": "Customer not found"})
        return json.dumps(result)

    if name == "get_orders":
        results = order_service.get_orders_for_customer(arguments["customer_id"])
        if not results:
            return json.dumps({"error": "No orders found for this customer"})
        return json.dumps(results)

    if name == "lookup_order":
        result = order_service.lookup_order(arguments["order_id"])
        if result is None:
            return json.dumps({"error": "Order not found"})
        return json.dumps(result)

    if name == "check_refund_eligibility":
        order = order_service.lookup_order(arguments["order_id"])
        if order is None:
            return json.dumps({"error": "Order not found"})
        report = order_service.check_refund_eligibility(order)
        return json.dumps(report)

    if name == "get_refund_policy":
        return REFUND_POLICY

    if name == "process_refund":
        record = refund_service.create_refund_request(
            order_id=arguments["order_id"],
            customer_id=arguments["customer_id"],
            amount=arguments["amount"],
            status=arguments["status"],
            reason=arguments["reason"],
            policy_sections=arguments["policy_sections"],
            agent_notes=arguments["agent_notes"],
        )
        return json.dumps(record)

    return json.dumps({"error": f"Unknown tool: {name}"})
