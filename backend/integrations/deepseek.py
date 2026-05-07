"""
DeepSeek API 封装模块。

基于 openai SDK（DeepSeek 兼容 OpenAI 接口），
提供同步调用和流式输出两种方式。
"""
import logging
from typing import AsyncGenerator

from openai import AsyncOpenAI

from backend.config import settings

logger = logging.getLogger(__name__)

_client: AsyncOpenAI | None = None


def get_client() -> AsyncOpenAI:
    """
    返回全局单例 AsyncOpenAI 客户端。

    TODO: 实现懒加载逻辑
    """
    raise NotImplementedError


async def chat_completion(
    messages: list[dict],
    temperature: float = 0.7,
    max_tokens: int = 2048,
) -> str:
    """
    同步调用 DeepSeek，返回完整回复文本。

    Args:
        messages:    OpenAI 格式的消息列表
        temperature: 采样温度，0-1，越低越确定性
        max_tokens:  最大输出 token 数

    Returns:
        模型生成的文本内容

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


async def stream_completion(
    messages: list[dict],
    temperature: float = 0.7,
) -> AsyncGenerator[str, None]:
    """
    流式调用 DeepSeek，逐 token yield 文本片段。

    Args:
        messages:    OpenAI 格式的消息列表
        temperature: 采样温度

    Yields:
        每次 yield 一个 token 字符串片段

    TODO: 实现业务逻辑
    """
    raise NotImplementedError
    yield  # 使函数成为异步生成器，占位用
