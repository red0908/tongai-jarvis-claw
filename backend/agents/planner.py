"""
Planner Agent — LangGraph 规划节点。

状态图结构：
  retrieve_context → plan_tasks →(error?)→ END
                                ↓(ok)
                           write_to_feishu → END
"""
import logging
from typing import Optional

from langgraph.graph import END, StateGraph
from typing_extensions import TypedDict

logger = logging.getLogger(__name__)


# ---------- 状态定义 ----------

class PlanState(TypedDict):
    goal: str                    # 用户输入的目标
    sender_id: str               # 飞书用户 open_id
    context: str                 # RAG 检索到的背景信息
    tasks: list[str]             # 拆解出的任务列表
    error: Optional[str]         # 错误信息；非 None 时终止图


# ---------- 节点函数 ----------

async def node_retrieve_context(state: PlanState) -> PlanState:
    """
    节点1：从 RAG 知识库检索与目标相关的用户背景。

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


async def node_plan_tasks(state: PlanState) -> PlanState:
    """
    节点2：调用 DeepSeek，基于用户背景将目标拆解为 3-7 个具体任务。

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


async def node_write_to_feishu(state: PlanState) -> PlanState:
    """
    节点3：将任务写入飞书多维表格，并发送卡片消息给用户。

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


# ---------- 条件路由 ----------

def _route_after_plan(state: PlanState) -> str:
    """计划节点后的路由：有错误则结束，否则进入写入节点。"""
    return "end" if state.get("error") else "write"


# ---------- 图构建 ----------

def build_plan_graph() -> "CompiledGraph":  # type: ignore[name-defined]
    graph: StateGraph = StateGraph(PlanState)

    graph.add_node("retrieve", node_retrieve_context)
    graph.add_node("plan", node_plan_tasks)
    graph.add_node("write", node_write_to_feishu)

    graph.set_entry_point("retrieve")
    graph.add_edge("retrieve", "plan")
    graph.add_conditional_edges(
        "plan",
        _route_after_plan,
        {"write": "write", "end": END},
    )
    graph.add_edge("write", END)

    return graph.compile()


planner_graph = build_plan_graph()
