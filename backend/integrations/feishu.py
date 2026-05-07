"""
飞书 API 封装模块。

覆盖能力：
- tenant_access_token 获取与缓存（2 小时自动刷新）
- 发送文本消息 / 富文本卡片
- 多维表格追加行
- Webhook 签名校验
"""
import logging
import time

import httpx

from backend.config import settings

logger = logging.getLogger(__name__)

FEISHU_BASE_URL = "https://open.feishu.cn/open-apis"

# Token 本地缓存，避免频繁请求
_token_cache: dict = {"token": None, "expires_at": 0.0}


# ---------- 认证 ----------

async def get_access_token() -> str:
    """
    获取 tenant_access_token，有效期 2 小时，带本地缓存。
    提前 60 秒刷新，避免 token 在使用中过期。

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


# ---------- 消息发送 ----------

async def send_message(open_id: str, text: str) -> None:
    """
    向指定用户（open_id）发送文本消息。

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


async def send_card(open_id: str, markdown_content: str) -> None:
    """
    向指定用户发送飞书消息卡片（富文本，支持 Markdown）。
    用于任务列表、规划结果等需要格式化展示的场景。

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


# ---------- 多维表格 ----------

async def add_table_row(fields: dict) -> str:
    """
    向飞书多维表格追加一行记录。

    Args:
        fields: 字段字典，key 为列名，value 为单元格内容
                例如 {"任务": "完成 RAG 模块", "状态": "待开始", "来源目标": "..."}

    Returns:
        新行的 record_id

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


# ---------- 安全校验 ----------

def verify_feishu_token(body: dict, headers: dict) -> None:
    """
    校验飞书 Webhook 请求的合法性。
    若校验失败，抛出 HTTPException(403)。

    TODO: 实现业务逻辑（根据是否开启加密选择不同校验方式）
    """
    raise NotImplementedError
