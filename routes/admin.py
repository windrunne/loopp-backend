from __future__ import annotations

from fastapi import APIRouter

from controllers.admin_controller import (
    list_sessions,
    get_session_detail,
    list_refunds,
    list_customers,
    customer_orders,
    list_orders,
)

router = APIRouter(prefix="/api/admin", tags=["admin"])


@router.get("/sessions")
async def sessions():
    return await list_sessions()


@router.get("/sessions/{session_id}")
async def session_detail(session_id: str):
    return await get_session_detail(session_id)


@router.get("/refunds")
async def refunds():
    return await list_refunds()


@router.get("/customers")
async def customers():
    return await list_customers()


@router.get("/customers/{customer_id}/orders")
async def orders_for_customer(customer_id: str):
    return await customer_orders(customer_id)


@router.get("/orders")
async def orders():
    return await list_orders()
