import logging
from typing import AsyncGenerator

from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

logger = logging.getLogger(__name__)

router = APIRouter(tags=["对话"])


# ---------- 请求 / 响应模型 ----------

class ChatRequest(BaseModel):
    message: str
    user_id: str


class RagSource(BaseModel):
    source: str
    text: str


class ChatResponse(BaseModel):
    reply: str
    rag_sources: list[RagSource] = []


# ---------- 业务函数（供 webhook 直接调用）----------

async def handle_chat(user_text: str, sender_id: str) -> None:
    """
    处理一次对话请求的完整流程：
    1. RAG 检索知识库
    2. 拼装对话历史 + system prompt
    3. 调用 DeepSeek 生成回复
    4. 持久化对话记录
    5. 通过飞书推送回复

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


async def _stream_chat(user_text: str, user_id: str) -> AsyncGenerator[str, None]:
    """
    流式对话生成器，产出 SSE 格式事件字符串。
    事件类型：
      - {"type": "thinking", "content": "..."}  Agent 思考步骤
      - {"type": "token",    "content": "..."}  逐 token 输出
      - {"type": "memory",   "items": [...]}    RAG 召回内容
      - {"type": "done"}                        结束标志

    TODO: 实现业务逻辑
    """
    raise NotImplementedError
    yield  # 使函数成为生成器，占位用


# ---------- HTTP 端点 ----------

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """普通对话（同步，适合简单问答）"""
    raise NotImplementedError


@router.post("/chat/stream")
async def chat_stream(request: ChatRequest) -> StreamingResponse:
    """流式对话（SSE），实时返回 Agent 思考过程与 token"""
    return StreamingResponse(
        _stream_chat(request.message, request.user_id),
        media_type="text/event-stream",
    )
