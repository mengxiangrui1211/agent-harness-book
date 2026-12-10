#!/usr/bin/env python3
"""《执辔》第 10 章章首图：浑天仪（道德经「有物混成……周行而不殆」意象）。

流水线：scripts/design/ch10_opener_v2.jpg（AI 铜版画原稿）
  → 白点归一化（235+ 全部推纯白，消除 JPG 渐晕灰底）
  → 等比缩放至版面宽度 1440
输出 docs/images/ch10_opener.png。原稿不动，可重复执行。
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "scripts" / "design" / "ch10_opener_v2.jpg"
OUT = ROOT / "docs" / "images" / "ch10_opener.png"

TARGET_W = 1440
WHITE_POINT = 235


def main():
    img = Image.open(SRC).convert("RGB")
    # LUT：>= WHITE_POINT 的通道值全部推到 255
    lut = [255 if i >= WHITE_POINT else i for i in range(256)]
    r, g, b = img.split()
    r = r.point(lut)
    g = g.point(lut)
    b = b.point(lut)
    img = Image.merge("RGB", (r, g, b))

    h = round(img.height * TARGET_W / img.width)
    img = img.resize((TARGET_W, h), Image.LANCZOS)
    img.save(OUT, "PNG")
    print(f"saved: {OUT} ({TARGET_W}x{h})")


if __name__ == "__main__":
    main()
