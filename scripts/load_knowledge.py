"""
知识库一键入库脚本。

用法：
  python scripts/load_knowledge.py                                   # 全量入库
  python scripts/load_knowledge.py --file knowledge/current_goals.md # 更新单文件
"""
import argparse
import sys
from pathlib import Path

# 将项目根目录加入 Python 路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.rag.knowledge_loader import load_all, load_file


def main() -> None:
    parser = argparse.ArgumentParser(description="OpenClaw 知识库入库工具")
    parser.add_argument("--file", type=str, default=None, help="指定单个 Markdown 文件路径")
    args = parser.parse_args()

    if args.file:
        filepath = Path(args.file)
        if not filepath.exists():
            print(f"❌ 文件不存在：{filepath}")
            sys.exit(1)
        count = load_file(filepath)
        print(f"✅ 已入库 {filepath.name}：{count} 个分块")
    else:
        stats = load_all()
        total = sum(stats.values())
        print(f"✅ 全量入库完成：{len(stats)} 个文件，共 {total} 个分块")
        for filename, count in stats.items():
            print(f"   {filename}: {count} 块")


if __name__ == "__main__":
    main()
