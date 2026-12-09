#!/usr/bin/env python3
"""《执辔》站点 logo 渲染：橙色朱印 + 白色骑士马头（♞，Segoe UI Symbol）。

输出 docs/images/logo.png（256×256，512 超采样抗锯齿），同时用作 favicon。
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images" / "logo.png"
SIZE = 512          # 超采样画布
FINAL = 256         # 输出尺寸
ORANGE = "#FF7A1A"
INK = "#0A0A0B"

img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

# 橙色圆角方印
d.rounded_rectangle([16, 16, SIZE - 16, SIZE - 16], radius=80, fill=ORANGE)

# 白色骑士马头（居中，占印面约 72%）
font = ImageFont.truetype(r"C:\Windows\Fonts\seguisym.ttf", 340)
bbox = d.textbbox((0, 0), "\u265E", font=font)
gw, gh = bbox[2] - bbox[0], bbox[3] - bbox[1]
gx = (SIZE - gw) / 2 - bbox[0]
gy = (SIZE - gh) / 2 - bbox[1]
d.text((gx, gy), "\u265E", font=font, fill="white")

img = img.resize((FINAL, FINAL), Image.LANCZOS)
img.save(OUT, "PNG")
print(f"saved: {OUT}")
