# ACME Refund Agent — Backend

FastAPI backend hosting the AI refund agent, built with OpenAI function-calling and Server-Sent Events streaming.

## Stack

| Tool | Version | Purpose |
|------|---------|---------|
| FastAPI | 0.115 | Web framework + routing |
| Uvicorn | 0.34 | ASGI server |
| Pydantic | 2 | Request/response validation |
| OpenAI SDK | 1.58 | gpt-4o-mini with streaming function-calling |
| python-dotenv | 1.0 | Environment variable loading |

## Project Structure

```
backend/
├── main.py                    # FastAPI app, CORS middleware, router registration
│
├── constants/
│   ├── policy.py              # REFUND_POLICY text, NON_REFUNDABLE_CATEGORIES,
│   │                          #   ESCALATION_THRESHOLD, RETURN_WINDOW_DAYS
│   └── prompts.py             # SYSTEM_PROMPT (embeds full policy, agent rules)
│
├── utils/
│   └── sse.py                 # sse_frame(event, data) → SSE-formatted string
│
├── agent/
│   ├── agent.py               # AgentSession class — streaming tool-calling loop
│   └── tools.py               # TOOL_SCHEMAS (OpenAI function definitions) + execute_tool()
│
├── services/
│   ├── customer_service.py    # lookup_customer, lookup_customer_by_email, get_all_customers
│   ├── order_service.py       # lookup_order, get_orders_for_customer, check_refund_eligibility
│   ├── refund_service.py      # create_refund_request, get_all_refund_requests
│   └── session_service.py     # get_or_create_session, get_session, get_all_sessions
│
├── controllers/
│   ├── chat_controller.py     # handle_chat_stream — validates request, returns StreamingResponse
│   └── admin_controller.py    # list_sessions, get_session_detail, list_refunds, …
│
├── routes/
│   ├── chat.py                # POST /api/chat/stream → chat_controller
│   └── admin.py               # GET  /api/admin/*    → admin_controller
│
├── models/
│   └── schemas.py             # Pydantic models: ChatRequest, ReasoningStep, RefundRecord, …
│
├── data/
│   ├── customers.py           # In-memory data store: CUSTOMERS, ORDERS, REFUND_REQUESTS lists
│   ├── database.py            # Backward-compat shim (re-exports from services/)
│   └── policy.py              # Backward-compat shim (re-exports from constants/)
│
├── requirements.txt
├── .env.example
└── .env                       # git-ignored, add OPENAI_API_KEY here
```

## Setup

```bash
pip3 install -r requirements.txt
cp .env.example .env
# Edit .env and set OPENAI_API_KEY=sk-...
python3 -m uvicorn main:app --reload --port 8000
```

## API Endpoints

### Chat

| Method | Path | Body | Description |
|--------|------|------|-------------|
| `POST` | `/api/chat/stream` | `{ session_id, customer_id, message }` | SSE streaming response |

#### SSE Event Types

| Event | Payload | Description |
|-------|---------|-------------|
| `token` | `{ content: string }` | One text chunk from the LLM |
| `reasoning` | `ReasoningStep` | Internal agent step (tool call, result, reply) |
| `done` | `{ session_id: string }` | Turn complete |

### Admin (read-only)

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/api/admin/sessions` | All active sessions with summary stats |
| `GET` | `/api/admin/sessions/{id}` | Full session: messages + reasoning steps |
| `GET` | `/api/admin/refunds` | All recorded refund decisions |
| `GET` | `/api/admin/customers` | All 15 synthetic customers |
| `GET` | `/api/admin/customers/{id}/orders` | Orders for one customer |
| `GET` | `/api/admin/orders` | All 20 orders |
| `GET` | `/api/health` | `{ "status": "ok" }` |

## Agent Loop

Each `AgentSession` runs this loop per message:

```
1. Append user message → log "user_message" reasoning step → yield SSE
2. Call gpt-4o-mini (streaming, tools=TOOL_SCHEMAS)
3. Collect streamed tokens → yield SSE "token" events
4. If tool_calls in response:
     for each tool call:
       → log "tool_call" reasoning step
       → execute_tool() dispatches to services/
       → log "tool_result" reasoning step
       → if process_refund: capture refund_outcome on session
     → go back to step 2 (max 10 rounds)
5. If text reply: log "assistant_reply" → yield SSE "done"
```

## Available Tools (LLM Function Schemas)

| Tool | Service | Description |
|------|---------|-------------|
| `lookup_customer` | customer_service | Find customer by ID |
| `lookup_customer_by_email` | customer_service | Find customer by email |
| `get_orders` | order_service | All orders for a customer |
| `lookup_order` | order_service | Single order by ID |
| `check_refund_eligibility` | order_service | Full policy eligibility report |
| `get_refund_policy` | constants | Returns the full policy text |
| `process_refund` | refund_service | Records the final decision (approved/denied/escalated) |

## Synthetic Data

The `data/customers.py` file contains 15 customers and 20 orders specifically designed to exercise every policy rule:

| Scenario | Customer | Order |
|----------|----------|-------|
| Eligible refund (within window) | Alice Johnson | ORD-10001 |
| Gift card — non-refundable | Alice Johnson | ORD-10002 |
| Outside 30-day window (42 days) | Carol Chen | ORD-10004 |
| Over $500 — requires escalation | David Kim | ORD-10005 |
| Perishable food — non-refundable | Frank Williams | ORD-10008 |
| Over $500 furniture — escalation | Grace Okafor | ORD-10009 |
| Digital goods — non-refundable | Henry Tanaka | ORD-10010 |
| Personalized item — non-refundable | James O'Brien | ORD-10012 |
| Clearance / final sale | Karen Novak | ORD-10014 |
| Out-of-window (56 days) | Leo Fontaine | ORD-10015 |
| Swimwear — non-refundable | Nathan Gupta | ORD-10017 |

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | Yes | Used by `agent/agent.py` via `os.getenv("OPENAI_API_KEY")` |
