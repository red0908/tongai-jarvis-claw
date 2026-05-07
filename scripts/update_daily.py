"""
每日记录快速更新脚本。

用法：
  python scripts/update_daily.py           # 创建今天的记录文件（若不存在）并入库
  python scripts/update_daily.py --date 2026-05-07  # 指定日期
"""
import argparse
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

DAILY_DIR = Path("knowledge/daily_records")

TEMPLATE = """\
# {date} 日记录

## 今日完成

- 

## 遇到的问题

- 

## 明日计划

- 

---
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="创建并入库每日记录")
    parser.add_argument("--date", type=str, default=str(date.today()), help="日期，格式 YYYY-MM-DD")
    args = parser.parse_args()

    DAILY_DIR.mkdir(parents=True, exist_ok=True)
    filepath = DAILY_DIR / f"{args.date}.md"

    if not filepath.exists():
        filepath.write_text(TEMPLATE.format(date=args.date), encoding="utf-8")
        print(f"📝 已创建：{filepath}")
        print("   请先编辑文件，填写今日内容后重新运行此脚本入库。")
    else:
        from backend.rag.knowledge_loader import load_file
        count = load_file(filepath)
        print(f"✅ 已入库 {filepath.name}：{count} 个分块")


if __name__ == "__main__":
    main()
