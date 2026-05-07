"""
Embedding 工具模块。

使用 BAAI/bge-small-zh-v1.5 本地模型，中文优化，免费。
模型首次加载约 10-20 秒，之后全局复用（单例模式）。
"""
import logging
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from sentence_transformers import SentenceTransformer

logger = logging.getLogger(__name__)

_MODEL_NAME = "BAAI/bge-small-zh-v1.5"
_BGE_QUERY_PREFIX = "为这个句子生成表示以用于检索相关文章："

_model: "SentenceTransformer | None" = None


def get_embedder() -> "SentenceTransformer":
    """
    返回全局单例 Embedder，首次调用时加载模型。

    TODO: 实现懒加载逻辑
    """
    raise NotImplementedError


def embed(texts: list[str]) -> list[list[float]]:
    """
    将一组文本转换为归一化向量列表。

    Args:
        texts: 待 Embedding 的文本列表（文档片段）

    Returns:
        与 texts 等长的向量列表，每个向量维度为 512

    TODO: 实现业务逻辑
    """
    raise NotImplementedError


def embed_query(query: str) -> list[float]:
    """
    将检索 query 转换为向量。
    BGE 模型对 query 需加专用前缀以提升检索效果。

    Args:
        query: 用户查询文本

    Returns:
        归一化向量，维度 512

    TODO: 实现业务逻辑
    """
    raise NotImplementedError
