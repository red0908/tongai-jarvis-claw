"""
文本分块模块。

分块策略（段落优先）：
1. 先按 '---' 分隔符切分为语义段落
2. 段落超过 chunk_size 时，按句子边界（。！？\n）二次切分
3. 相邻块保留 overlap 字符重叠，减少边界信息丢失
"""
import logging
import re

logger = logging.getLogger(__name__)

# 句子结束符
_SENTENCE_END_RE = re.compile(r"(?<=[。！？\n])")


def chunk_markdown(
    text: str,
    chunk_size: int = 300,
    overlap: int = 50,
) -> list[str]:
    """
    对 Markdown 文本进行分块。

    Args:
        text:       原始 Markdown 文本
        chunk_size: 单个分块的最大字符数
        overlap:    相邻分块的重叠字符数

    Returns:
        分块文本列表，每块不超过 chunk_size 字符

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


def _split_sentences(text: str) -> list[str]:
    """
    按句子边界切分文本。

    TODO: 实现业务逻辑
    """
    raise NotImplementedError
