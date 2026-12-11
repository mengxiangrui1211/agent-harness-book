#!/usr/bin/env python3
"""《执辔》第 12 章章首图：庖丁解牛（庄子「臣之所好者道也，进乎技矣」意象）。

流水线：scripts/design/ch12_opener_v2.jpg（AI 铜版画原稿，v1 被生图安全检查拦截后改温和措辞）
  → 白点归一化（235+ 全部推纯白） → 等比缩放至 1440
输出 docs/images/ch12_opener.png。原稿不动，可重复执行。
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "scripts" / "design" / "ch12_opener_v2.jpg"
OUT = ROOT / "docs" / "images" / "ch12_opener.png"

TARGET_W = 1440
WHITE_POINT = 235


def main():
    img = Image.open(SRC).convert("RGB")
    lut = [255 if v >= WHITE_POINT else v for v in range(256)]
    r, g, b = img.split()
    img = Image.merge("RGB", (r.point(lut), g.point(lut), b.point(lut)))

    h = round(img.height * TARGET_W / img.width)
    img = img.resize((TARGET_W, h), Image.LANCZOS)
    img.save(OUT, "PNG")
    print(f"saved: {OUT} ({TARGET_W}x{h})")


if __name__ == "__main__":
    main()
