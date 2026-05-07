"""
RAG 检索效果快速验证脚本。

用法：python scripts/test_rag.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.rag.retriever import retrieve

TEST_QUERIES = [
    "我的求职目标是什么",
    "我会哪些技术栈",
    "我今天要做什么",
    "OpenClaw 项目是什么",
]


def main() -> None:
    print("=" * 60)
    print("OpenClaw RAG 检索测试")
    print("=" * 60)

    for query in TEST_QUERIES:
        print(f"\n📌 问：{query}")
        results = retrieve(query, top_k=2)
        if not results:
            print("   ⚠️  无结果，请先执行 load_knowledge.py 入库")
            continue
        for i, doc in enumerate(results, 1):
            source = doc.metadata.get("source", "unknown")
            snippet = doc.text[:100].replace("\n", " ")
            score = 1 - doc.distance  # 转为相似度（0~1，越高越好）
            print(f"   [{i}] ({source}) 相似度={score:.3f}")
            print(f"       {snippet}...")


if __name__ == "__main__":
    main()
