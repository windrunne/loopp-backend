"""Service layer for order-related operations."""

from __future__ import annotations

from datetime import date
from typing import Optional

from constants.policy import (
    NON_REFUNDABLE_CATEGORIES,
    ESCALATION_THRESHOLD,
    RETURN_WINDOW_DAYS,
)
from data.customers import ORDERS


def get_orders_for_customer(customer_id: str) -> list[dict]:
    return [o for o in ORDERS if o["customer_id"].upper() == customer_id.upper()]


def lookup_order(order_id: str) -> Optional[dict]:
    for o in ORDERS:
        if o["order_id"].upper() == order_id.upper():
            return o
    return None


def days_since_delivery(order: dict) -> int:
    delivery = date.fromisoformat(order["delivery_date"])
    return (date.today() - delivery).days


def is_within_return_window(order: dict) -> bool:
    return days_since_delivery(order) <= RETURN_WINDOW_DAYS


def has_final_sale_item(order: dict) -> bool:
    return order.get("is_final_sale", False)


def contains_non_refundable_category(order: dict) -> list[str]:
    hits: list[str] = []
    for item in order.get("items", []):
        if item.get("category") in NON_REFUNDABLE_CATEGORIES:
            hits.append(f"{item['name']} ({item['category']})")
    return hits


def check_duplicate_order(order: dict) -> Optional[dict]:
    """Return another order by the same customer, same items, same day."""
    for o in ORDERS:
        if (
            o["order_id"] != order["order_id"]
            and o["customer_id"] == order["customer_id"]
            and o["order_date"] == order["order_date"]
            and sorted([i["name"] for i in o["items"]])
            == sorted([i["name"] for i in order["items"]])
        ):
            return o
    return None


def check_refund_eligibility(order: dict) -> dict:
    """Run a full eligibility check on an order."""
    non_refundable = contains_non_refundable_category(order)
    duplicate = check_duplicate_order(order)
    within_window = is_within_return_window(order)
    days = days_since_delivery(order)

    return {
        "order_id": order["order_id"],
        "customer_id": order["customer_id"],
        "total": order["total"],
        "days_since_delivery": days,
        "within_30_day_window": within_window,
        "is_final_sale": has_final_sale_item(order),
        "non_refundable_items": non_refundable,
        "requires_escalation": order["total"] > ESCALATION_THRESHOLD,
        "is_duplicate_order": duplicate is not None,
        "duplicate_order_id": duplicate["order_id"] if duplicate else None,
    }


def get_all_orders() -> list[dict]:
    return list(ORDERS)
