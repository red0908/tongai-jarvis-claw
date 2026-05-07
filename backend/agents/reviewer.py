"""
Reviewer Agent — 结果审查节点（Phase 3）。

检查 Executor 的执行结果是否满足原始目标：
- 满足 → review_feedback = None，流程终止
- 不满足 && retry_count < 2 → 填写 feedback，触发 Planner 重新规划
- 不满足 && retry_count >= 2 → 强制终止，输出当前最优结果
"""
import logging

logger = logging.getLogger(__name__)

# 最大重试次数，防止无限循环
MAX_RETRY = 2


async def node_review_results(state: dict) -> dict:
    """
    审查执行结果，判断是否满足原始目标。

    判断逻辑：
    1. 调用 DeepSeek 对比 goal 与 execution_results
    2. LLM 输出 {"passed": bool, "feedback": str}
    3. 根据 passed 和 retry_count 决定 review_feedback

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


def _route_after_review(state: dict) -> str:
    """
    Reviewer 后的路由：
    - "replan"  → 回到 Planner 重新规划
    - "finish"  → 输出最终结果，结束图
    """
    if state.get("review_feedback") and state.get("retry_count", 0) < MAX_RETRY:
        return "replan"
    return "finish"


async def node_finalize(state: dict) -> dict:
    """
    生成最终输出，推送给用户（飞书 + 写入飞书表格）。

    TODO: 实现业务逻辑
    """
    raise NotImplementedError
