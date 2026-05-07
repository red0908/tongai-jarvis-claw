"""
知识库文档加载模块。

负责读取 knowledge/ 目录下的 Markdown 文档，
执行分块，并调用 retriever 入库 Chroma。
"""
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

KNOWLEDGE_DIR = Path("knowledge")


def load_file(filepath: Path) -> int:
    """
    加载单个 Markdown 文件到 Chroma。

    流程：读取文本 → 分块 → 生成 doc_id → upsert

    Args:
        filepath: Markdown 文件路径

    Returns:
        成功入库的分块数量

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


def load_all(knowledge_dir: Path = KNOWLEDGE_DIR) -> dict[str, int]:
    """
    递归加载 knowledge_dir 下所有 .md 文件。

    Returns:
        {文件名: 入库分块数} 的统计字典

    TODO: 实现业务逻辑
    """
    raise NotImplementedError
