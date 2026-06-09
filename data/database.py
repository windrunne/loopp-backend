"""Backward-compatibility shim — all logic has moved to services/.

Import from services.customer_service, services.order_service, or
services.refund_service instead.
"""

from services.customer_service import (
    lookup_customer,
    lookup_customer_by_email,
    get_all_customers,
)
from services.order_service import (
    get_orders_for_customer,
    lookup_order,
    days_since_delivery,
    is_within_return_window,
    has_final_sale_item,
    contains_non_refundable_category,
    check_duplicate_order,
    get_all_orders,
)
from services.refund_service import (
    create_refund_request,
    get_all_refund_requests,
)

__all__ = [
    "lookup_customer",
    "lookup_customer_by_email",
    "get_all_customers",
    "get_orders_for_customer",
    "lookup_order",
    "days_since_delivery",
    "is_within_return_window",
    "has_final_sale_item",
    "contains_non_refundable_category",
    "check_duplicate_order",
    "get_all_orders",
    "create_refund_request",
    "get_all_refund_requests",
]
