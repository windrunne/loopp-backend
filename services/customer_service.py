"""Service layer for customer-related operations."""

from __future__ import annotations

from typing import Optional

from data.customers import CUSTOMERS


def lookup_customer(customer_id: str) -> Optional[dict]:
    for c in CUSTOMERS:
        if c["id"].upper() == customer_id.upper():
            return c
    return None


def lookup_customer_by_email(email: str) -> Optional[dict]:
    for c in CUSTOMERS:
        if c["email"].lower() == email.lower():
            return c
    return None


def get_all_customers() -> list[dict]:
    return list(CUSTOMERS)
