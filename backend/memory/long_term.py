"""
长期记忆模块 — 对话历史持久化（SQLite）。

服务重启后记忆不丢失，支持按 user_id 查询最近 N 条历史。
"""
import logging

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from backend.config import settings

logger = logging.getLogger(__name__)

_engine = create_async_engine(settings.DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(_engine, expire_on_commit=False)


async def save_message(user_id: str, role: str, content: str, source: str = "feishu") -> None:
    """
    持久化一条对话消息到 SQLite。

    Args:
        user_id: 用户标识（飞书 open_id 或 web session id）
        role:    "user" 或 "assistant"
        content: 消息内容
        source:  消息来源，"feishu" 或 "web"

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


async def get_recent_history(user_id: str, limit: int = 5) -> list[dict]:
    """
    获取指定用户最近 limit 条对话记录，按时间升序返回。
    返回格式兼容 OpenAI messages：[{"role": ..., "content": ...}, ...]

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


async def get_session() -> AsyncSession:
    """异步数据库 session 上下文管理器（供其他模块使用）。"""
    async with AsyncSessionLocal() as session:
        yield session
