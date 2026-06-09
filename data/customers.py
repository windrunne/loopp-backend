from __future__ import annotations

from datetime import date, timedelta

_today = date.today()


def _days_ago(n: int) -> str:
    return (_today - timedelta(days=n)).isoformat()


CUSTOMERS: list[dict] = [
    {
        "id": "CUST-001",
        "name": "Alice Johnson",
        "email": "alice.johnson@email.com",
        "phone": "+1-555-0101",
        "membership": "Gold",
        "account_created": "2022-03-15",
    },
    {
        "id": "CUST-002",
        "name": "Bob Martinez",
        "email": "bob.martinez@email.com",
        "phone": "+1-555-0102",
        "membership": "Silver",
        "account_created": "2023-01-20",
    },
    {
        "id": "CUST-003",
        "name": "Carol Chen",
        "email": "carol.chen@email.com",
        "phone": "+1-555-0103",
        "membership": "Bronze",
        "account_created": "2023-06-10",
    },
    {
        "id": "CUST-004",
        "name": "David Kim",
        "email": "david.kim@email.com",
        "phone": "+1-555-0104",
        "membership": "Gold",
        "account_created": "2021-11-05",
    },
    {
        "id": "CUST-005",
        "name": "Eva Petrova",
        "email": "eva.petrova@email.com",
        "phone": "+1-555-0105",
        "membership": "Silver",
        "account_created": "2022-08-22",
    },
    {
        "id": "CUST-006",
        "name": "Frank Williams",
        "email": "frank.williams@email.com",
        "phone": "+1-555-0106",
        "membership": "Bronze",
        "account_created": "2024-02-14",
    },
    {
        "id": "CUST-007",
        "name": "Grace Okafor",
        "email": "grace.okafor@email.com",
        "phone": "+1-555-0107",
        "membership": "Gold",
        "account_created": "2021-05-30",
    },
    {
        "id": "CUST-008",
        "name": "Henry Tanaka",
        "email": "henry.tanaka@email.com",
        "phone": "+1-555-0108",
        "membership": "Silver",
        "account_created": "2023-09-01",
    },
    {
        "id": "CUST-009",
        "name": "Isabel Rivera",
        "email": "isabel.rivera@email.com",
        "phone": "+1-555-0109",
        "membership": "Bronze",
        "account_created": "2024-04-18",
    },
    {
        "id": "CUST-010",
        "name": "James O'Brien",
        "email": "james.obrien@email.com",
        "phone": "+1-555-0110",
        "membership": "Gold",
        "account_created": "2022-01-07",
    },
    {
        "id": "CUST-011",
        "name": "Karen Novak",
        "email": "karen.novak@email.com",
        "phone": "+1-555-0111",
        "membership": "Silver",
        "account_created": "2023-07-25",
    },
    {
        "id": "CUST-012",
        "name": "Leo Fontaine",
        "email": "leo.fontaine@email.com",
        "phone": "+1-555-0112",
        "membership": "Bronze",
        "account_created": "2024-01-03",
    },
    {
        "id": "CUST-013",
        "name": "Mia Johansson",
        "email": "mia.johansson@email.com",
        "phone": "+1-555-0113",
        "membership": "Gold",
        "account_created": "2021-09-12",
    },
    {
        "id": "CUST-014",
        "name": "Nathan Gupta",
        "email": "nathan.gupta@email.com",
        "phone": "+1-555-0114",
        "membership": "Silver",
        "account_created": "2022-12-01",
    },
    {
        "id": "CUST-015",
        "name": "Olivia Santos",
        "email": "olivia.santos@email.com",
        "phone": "+1-555-0115",
        "membership": "Bronze",
        "account_created": "2024-05-20",
    },
]


ORDERS: list[dict] = [
    # --- Alice Johnson (CUST-001) ---
    {
        "order_id": "ORD-10001",
        "customer_id": "CUST-001",
        "items": [{"name": "Wireless Headphones", "price": 149.99, "category": "Electronics"}],
        "total": 149.99,
        "order_date": _days_ago(10),
        "delivery_date": _days_ago(7),
        "status": "Delivered",
        "is_final_sale": False,
    },
    {
        "order_id": "ORD-10002",
        "customer_id": "CUST-001",
        "items": [{"name": "$50 Gift Card", "price": 50.00, "category": "Gift Cards"}],
        "total": 50.00,
        "order_date": _days_ago(5),
        "delivery_date": _days_ago(5),
        "status": "Delivered",
        "is_final_sale": True,
    },
    # --- Bob Martinez (CUST-002) ---
    {
        "order_id": "ORD-10003",
        "customer_id": "CUST-002",
        "items": [
            {"name": "Running Shoes", "price": 129.95, "category": "Footwear"},
            {"name": "Sports Socks 3-Pack", "price": 24.99, "category": "Apparel"},
        ],
        "total": 154.94,
        "order_date": _days_ago(20),
        "delivery_date": _days_ago(17),
        "status": "Delivered",
        "is_final_sale": False,
    },
    # --- Carol Chen (CUST-003) ---
    {
        "order_id": "ORD-10004",
        "customer_id": "CUST-003",
        "items": [{"name": "Premium Laptop Stand", "price": 89.00, "category": "Office"}],
        "total": 89.00,
        "order_date": _days_ago(45),
        "delivery_date": _days_ago(42),
        "status": "Delivered",
        "is_final_sale": False,
    },
    # --- David Kim (CUST-004) ---
    {
        "order_id": "ORD-10005",
        "customer_id": "CUST-004",
        "items": [{"name": "4K Monitor", "price": 699.99, "category": "Electronics"}],
        "total": 699.99,
        "order_date": _days_ago(12),
        "delivery_date": _days_ago(8),
        "status": "Delivered",
        "is_final_sale": False,
    },
    {
        "order_id": "ORD-10006",
        "customer_id": "CUST-004",
        "items": [{"name": "USB-C Hub", "price": 45.00, "category": "Electronics"}],
        "total": 45.00,
        "order_date": _days_ago(12),
        "delivery_date": _days_ago(8),
        "status": "Delivered",
        "is_final_sale": False,
    },
    # --- Eva Petrova (CUST-005) ---
    {
        "order_id": "ORD-10007",
        "customer_id": "CUST-005",
        "items": [{"name": "Silk Dress", "price": 259.00, "category": "Apparel"}],
        "total": 259.00,
        "order_date": _days_ago(15),
        "delivery_date": _days_ago(12),
        "status": "Delivered",
        "is_final_sale": False,
    },
    # --- Frank Williams (CUST-006) ---
    {
        "order_id": "ORD-10008",
        "customer_id": "CUST-006",
        "items": [{"name": "Gourmet Chocolate Box", "price": 34.99, "category": "Perishable"}],
        "total": 34.99,
        "order_date": _days_ago(8),
        "delivery_date": _days_ago(6),
        "status": "Delivered",
        "is_final_sale": False,
    },
    # --- Grace Okafor (CUST-007) ---
    {
        "order_id": "ORD-10009",
        "customer_id": "CUST-007",
        "items": [
            {"name": "Ergonomic Chair", "price": 450.00, "category": "Furniture"},
            {"name": "Desk Lamp", "price": 65.00, "category": "Furniture"},
        ],
        "total": 515.00,
        "order_date": _days_ago(18),
        "delivery_date": _days_ago(14),
        "status": "Delivered",
        "is_final_sale": False,
    },
    # --- Henry Tanaka (CUST-008) ---
    {
        "order_id": "ORD-10010",
        "customer_id": "CUST-008",
        "items": [{"name": "Photo Editing Software", "price": 79.99, "category": "Digital Goods"}],
        "total": 79.99,
        "order_date": _days_ago(3),
        "delivery_date": _days_ago(3),
        "status": "Delivered",
        "is_final_sale": True,
    },
    # --- Isabel Rivera (CUST-009) ---
    {
        "order_id": "ORD-10011",
        "customer_id": "CUST-009",
        "items": [{"name": "Yoga Mat", "price": 39.99, "category": "Sports"}],
        "total": 39.99,
        "order_date": _days_ago(22),
        "delivery_date": _days_ago(19),
        "status": "Delivered",
        "is_final_sale": False,
    },
    # --- James O'Brien (CUST-010) ---
    {
        "order_id": "ORD-10012",
        "customer_id": "CUST-010",
        "items": [{"name": "Custom Engraved Watch", "price": 320.00, "category": "Personalized"}],
        "total": 320.00,
        "order_date": _days_ago(10),
        "delivery_date": _days_ago(6),
        "status": "Delivered",
        "is_final_sale": True,
    },
    # --- Karen Novak (CUST-011) ---
    {
        "order_id": "ORD-10013",
        "customer_id": "CUST-011",
        "items": [{"name": "Winter Jacket", "price": 189.00, "category": "Apparel"}],
        "total": 189.00,
        "order_date": _days_ago(5),
        "delivery_date": _days_ago(2),
        "status": "Delivered",
        "is_final_sale": False,
    },
    {
        "order_id": "ORD-10014",
        "customer_id": "CUST-011",
        "items": [{"name": "Clearance Boots", "price": 60.00, "category": "Footwear"}],
        "total": 60.00,
        "order_date": _days_ago(25),
        "delivery_date": _days_ago(22),
        "status": "Delivered",
        "is_final_sale": True,
    },
    # --- Leo Fontaine (CUST-012) ---
    {
        "order_id": "ORD-10015",
        "customer_id": "CUST-012",
        "items": [{"name": "Bluetooth Speaker", "price": 75.00, "category": "Electronics"}],
        "total": 75.00,
        "order_date": _days_ago(60),
        "delivery_date": _days_ago(56),
        "status": "Delivered",
        "is_final_sale": False,
    },
    # --- Mia Johansson (CUST-013) ---
    {
        "order_id": "ORD-10016",
        "customer_id": "CUST-013",
        "items": [
            {"name": "Standing Desk", "price": 549.00, "category": "Furniture"},
            {"name": "Monitor Arm", "price": 89.00, "category": "Office"},
        ],
        "total": 638.00,
        "order_date": _days_ago(14),
        "delivery_date": _days_ago(10),
        "status": "Delivered",
        "is_final_sale": False,
    },
    # --- Nathan Gupta (CUST-014) ---
    {
        "order_id": "ORD-10017",
        "customer_id": "CUST-014",
        "items": [{"name": "Swim Trunks", "price": 44.99, "category": "Swimwear"}],
        "total": 44.99,
        "order_date": _days_ago(9),
        "delivery_date": _days_ago(6),
        "status": "Delivered",
        "is_final_sale": False,
    },
    {
        "order_id": "ORD-10018",
        "customer_id": "CUST-014",
        "items": [{"name": "Mechanical Keyboard", "price": 159.00, "category": "Electronics"}],
        "total": 159.00,
        "order_date": _days_ago(7),
        "delivery_date": _days_ago(4),
        "status": "Delivered",
        "is_final_sale": False,
    },
    # --- Olivia Santos (CUST-015) ---
    {
        "order_id": "ORD-10019",
        "customer_id": "CUST-015",
        "items": [{"name": "Bouquet of Roses", "price": 65.00, "category": "Perishable"}],
        "total": 65.00,
        "order_date": _days_ago(4),
        "delivery_date": _days_ago(3),
        "status": "Delivered",
        "is_final_sale": False,
    },
    {
        "order_id": "ORD-10020",
        "customer_id": "CUST-015",
        "items": [{"name": "Ceramic Vase", "price": 42.00, "category": "Home Decor"}],
        "total": 42.00,
        "order_date": _days_ago(4),
        "delivery_date": _days_ago(3),
        "status": "Delivered",
        "is_final_sale": False,
    },
]

REFUND_REQUESTS: list[dict] = []
