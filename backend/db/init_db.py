"""
数据库初始化脚本。

创建所有表（若不存在），可重复执行，幂等安全。
用法：
  python backend/db/init_db.py     # 直接运行
  await init_db()                  # 在 FastAPI startup 中调用
"""
import asyncio
import logging

from sqlalchemy.ext.asyncio import create_async_engine

from backend.config import settings
from backend.db.models import Base

logger = logging.getLogger(__name__)


async def init_db() -> None:
    """创建所有表。若表已存在则跳过（checkfirst=True 默认行为）。"""
    engine = create_async_engine(settings.DATABASE_URL, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await engine.dispose()
    logger.info("数据库初始化完成：%s", settings.DATABASE_URL)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(init_db())
