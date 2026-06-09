from __future__ import annotations

from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.chat import router as chat_router
from routes.admin import router as admin_router

app = FastAPI(
    title="ACME Refund Agent API",
    version="1.0.0",
    description="AI Customer Support Agent for e-commerce refund processing",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)
app.include_router(admin_router)


@app.get("/api/health")
async def health():
    return {"status": "ok"}
