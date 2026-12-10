#!/usr/bin/env python3
"""第 1 章铜版画插画后处理：白点归一化 + 等比缩放，输出 docs/images/。

AI 原稿（scripts/design/ 下 JPG）背景带渐晕灰底，统一推到纯白后嵌入纸白页面。
原稿由 AI 生成（图内无文字），本脚本可重复执行（改参数重跑即可）。

章首图 ch1_workshop    → 章首无编号图　百工造车
雪崩图 ch1_avalanche   → 图 1-1　与雪崩赛跑（1.2 节）
御者图 ch1_charioteer  → 图 1-3　执辔（1.8 节）
（图 1-2 为 PIL 示意图 thresholds.png）

用法：python scripts/design_ch1_illustrations.py
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "scripts" / "design"
OUT = ROOT / "docs" / "images"

WHITE_POINT = 235          # >= 235 全部推到纯白
TARGET_WIDTH = 1500        # 页面展示约 800px，2x 视网膜屏留量

# (源文件, 输出文件, 目标宽高比 None=保持原比例)
JOBS = [
    ("ch1_workshop.jpg", "ch1_workshop.png", None),
    ("ch1_avalanche.jpg", "ch1_avalanche.png", None),
    ("ch1_charioteer.jpg", "ch1_charioteer.png", None),
]


def process(src: Path, out: Path) -> None:
    img = Image.open(src).convert("RGB")
    lut = [255 if v >= WHITE_POINT else min(255, int(v * 255 / WHITE_POINT))
           for _ in range(3) for v in range(256)]
    img = img.point(lut)
    if img.width > TARGET_WIDTH:
        h = round(img.height * TARGET_WIDTH / img.width)
        img = img.resize((TARGET_WIDTH, h), Image.LANCZOS)
    img.save(out, "PNG")
    print(f"{src.name} {Image.open(src).size} -> {out.name} {img.size}")


def main():
    OUT.mkdir(exist_ok=True)
    for src_name, out_name, _ratio in JOBS:
        process(SRC / src_name, OUT / out_name)


if __name__ == "__main__":
    main()
