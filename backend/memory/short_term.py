"""
短期记忆模块 — 当次对话上下文管理。

短期记忆存储在内存中（Python dict），服务重启后清空。
Key：user_id，Value：最近 N 条消息列表（OpenAI messages 格式）。
"""
import logging
from collections import defaultdict, deque

logger = logging.getLogger(__name__)

# 每个用户最多保留的上下文轮数（1 轮 = 1 user + 1 assistant）
MAX_TURNS = 10

# {user_id: deque([{"role": ..., "content": ...}, ...])}
_store: dict[str, deque] = defaultdict(lambda: deque(maxlen=MAX_TURNS * 2))


def add_message(user_id: str, role: str, content: str) -> None:
    """
    向短期记忆追加一条消息。

    Args:
        user_id: 用户标识
        role:    "user" 或 "assistant"
        content: 消息内容

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


def get_messages(user_id: str) -> list[dict]:
    """
    获取指定用户的当前上下文消息列表（OpenAI messages 格式）。

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


def clear(user_id: str) -> None:
    """清空指定用户的短期记忆。"""
    _store.pop(user_id, None)
