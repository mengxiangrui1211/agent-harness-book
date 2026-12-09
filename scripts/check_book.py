#!/usr/bin/env python3
"""书籍完整性校验脚本。

依据 scripts/chapters.json 校验：
1. 必备文件存在（README、序言、目录）
2. 每个章节/附录文件存在且路径符合命名规范
3. 章节文件包含合法 frontmatter（编号/篇/标题/状态）
4. 统计各章字数并输出报告
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DATA = ROOT / "scripts" / "chapters.json"

REQUIRED_FILES = ["README.md", "docs/00-序言.md", "docs/目录.md", "docs/index.md"]
STATUS_VALUES = {"未开始", "草稿", "初稿", "定稿"}


def count_words(text: str) -> int:
    """统计有效字数：去除 frontmatter 与 markdown 标记后的中英文字符数。"""
    text = re.sub(r"^---.*?---", "", text, flags=re.S)  # 去 frontmatter
    text = re.sub(r"```.*?```", "", text, flags=re.S)  # 去代码块
    text = re.sub(r"[#>*`\-\[\]\(\)\|\s]", "", text)  # 去标记与空白
    return len(text)


def parse_frontmatter(text: str) -> dict:
    m = re.match(r"^---\s*\n(.*?)\n---", text, flags=re.S)
    meta = {}
    if not m:
        return meta
    for line in m.group(1).splitlines():
        if ":" in line:
            key, _, val = line.partition(":")
            meta[key.strip()] = val.strip()
    return meta


def main() -> int:
    errors, warnings = [], []
    data = json.loads(DATA.read_text(encoding="utf-8"))

    for f in REQUIRED_FILES:
        if not (ROOT / f).exists():
            errors.append(f"缺少必备文件: {f}")

    report = []
    for ch in data["chapters"]:
        num = f"{ch['num']:02d}"
        path = DOCS / ch["part"] / f"{num}-{ch['title']}.md"
        if not path.exists():
            errors.append(f"章节文件缺失: {path}")
            continue
        text = path.read_text(encoding="utf-8")
        meta = parse_frontmatter(text)
        if not meta:
            errors.append(f"frontmatter 缺失: {path}")
        else:
            for key in ("编号", "篇", "标题", "状态"):
                if key not in meta:
                    errors.append(f"frontmatter 缺少字段 [{key}]: {path}")
            if meta.get("状态") not in STATUS_VALUES:
                errors.append(f"状态字段非法 ({meta.get('状态')}): {path}")
        wc = count_words(text)
        report.append((f"第{ch['num']}章", ch["title"], meta.get("状态", "?"), wc))

    for ap in data["appendices"]:
        path = DOCS / "附录" / f"{ap['id']}-{ap['title']}.md"
        if not path.exists():
            errors.append(f"附录文件缺失: {path}")

    print("=" * 72)
    print(f"{'章节':<8}{'标题':<44}{'状态':<8}{'字数':>8}")
    print("-" * 72)
    for label, title, status, wc in report:
        print(f"{label:<8}{title:<44}{status:<8}{wc:>8}")
    total = sum(wc for *_, wc in report)
    print("-" * 72)
    print(f"共 {len(report)} 章，总计约 {total} 字（目标 35—45 万字）")

    if warnings:
        print("\n警告:")
        for w in warnings:
            print(f"  ⚠ {w}")
    if errors:
        print("\n错误:")
        for e in errors:
            print(f"  ✗ {e}")
        return 1
    print("\n✓ 校验通过：所有章节文件与 frontmatter 完整。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
