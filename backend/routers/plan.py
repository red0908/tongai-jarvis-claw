import logging

from fastapi import APIRouter
from pydantic import BaseModel

logger = logging.getLogger(__name__)

router = APIRouter(tags=["规划"])


# ---------- 请求 / 响应模型 ----------

class PlanRequest(BaseModel):
    goal: str
    user_id: str


class PlanResponse(BaseModel):
    tasks: list[str]
    written_to_feishu: bool


# ---------- 业务函数（供 webhook 直接调用）----------

async def handle_plan(goal: str, sender_id: str) -> None:
    """
    处理一次目标规划请求的完整流程：
    1. 向飞书发送「处理中」提示
    2. 调用 LangGraph 规划 Agent（RAG 检索 → 拆解任务 → 写入飞书表格）
    3. 发送任务卡片消息

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


# ---------- HTTP 端点 ----------

@router.post("/plan", response_model=PlanResponse)
async def plan(request: PlanRequest) -> PlanResponse:
    """目标规划：将大目标拆解为可执行任务并写入飞书表格"""
    raise NotImplementedError
