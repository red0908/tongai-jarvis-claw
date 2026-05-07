import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.config import settings
from backend.db.init_db import init_db
from backend.routers import chat, plan, webhook

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="OpenClaw",
    description="私有 AI 助理 — 会记忆、会规划、完全私有",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router, prefix="/api")
app.include_router(plan.router, prefix="/api")
app.include_router(webhook.router)


@app.on_event("startup")
async def on_startup() -> None:
    logger.info("OpenClaw 启动中...")
    await init_db()
    logger.info("OpenClaw 就绪")


@app.get("/health", tags=["系统"])
async def health_check() -> dict:
    """服务健康检查"""
    return {"status": "ok", "service": "openclaw"}
