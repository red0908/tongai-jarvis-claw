import logging

from fastapi import APIRouter, Request

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/webhook", tags=["飞书 Webhook"])


@router.post("/feishu")
async def feishu_webhook(request: Request) -> dict:
    """
    接收飞书事件回调。

    处理流程：
    1. 响应飞书 URL 验证握手（type == "url_verification"）
    2. 校验 Webhook 签名，防止伪造请求
    3. 过滤非文本消息
    4. 按命令前缀路由：
       - "/plan <目标>"  → handle_plan()
       - 其他文本       → handle_chat()

    TODO: 实现业务逻辑
    """
    raise NotImplementedError
