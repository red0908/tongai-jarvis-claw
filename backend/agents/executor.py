"""
Executor Agent — 任务执行节点（Phase 3）。

负责对 Planner 输出的每个任务调用具体工具：
- RAG 检索补充背景
- DeepSeek 生成执行建议/内容
- 写入飞书表格
"""
import logging
from typing import Optional

from typing_extensions import TypedDict

logger = logging.getLogger(__name__)


# ---------- 状态定义 ----------

class AgentState(TypedDict):
    goal: str
    sender_id: str
    context: str
    plan: list[dict]                  # [{"task": str, "strategy": str}]
    execution_results: list[dict]     # [{"task": str, "result": str, "success": bool}]
    review_feedback: Optional[str]    # Reviewer 返回的反馈；None 表示通过
    retry_count: int                  # 当前已重试次数（最多 2 次）
    final_output: Optional[str]
    stream_events: list[str]          # 用于 SSE 推送的思考步骤列表


# ---------- 节点函数 ----------

async def node_execute_tasks(state: AgentState) -> AgentState:
    """
    对 plan 中的每个任务依次执行：
    1. RAG 检索该任务相关背景
    2. DeepSeek 生成执行内容
    3. 记录执行结果到 execution_results

    TODO: 实现业务逻辑
    """
    raise NotImplementedError
