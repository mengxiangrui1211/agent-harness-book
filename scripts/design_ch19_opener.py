# -*- coding: utf-8 -*-
"""第 19 章章首图后处理：白点归一化 + 缩版输出（book-engraving-illustration 流水线）。

原稿：scripts/design/ch19_opener.jpg（AI 铜版线刻，题记「陛下不能将兵，而善将将」）
输出：docs/images/ch19_opener.png
"""
from pathlib import Path

from PIL import Image

SRC = Path(__file__).resolve().parent / "design" / "ch19_opener.jpg"
DST = Path(__file__).resolve().parent.parent / "docs" / "images" / "ch19_opener.png"

WHITE_POINT = 235
TARGET_WIDTH = 1500


def main() -> None:
    img = Image.open(SRC).convert("RGB")
    lut = [
        255 if v >= WHITE_POINT else min(255, int(v * 255 / WHITE_POINT))
        for _ in range(3)
        for v in range(256)
    ]
    img = img.point(lut)
    if img.width > TARGET_WIDTH:
        img = img.resize(
            (TARGET_WIDTH, round(img.height * TARGET_WIDTH / img.width)),
            Image.LANCZOS,
        )
    DST.parent.mkdir(parents=True, exist_ok=True)
    img.save(DST)
    print(f"saved: {DST}  size={img.size}")


if __name__ == "__main__":
    main()
