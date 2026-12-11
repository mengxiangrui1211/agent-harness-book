# -*- coding: utf-8 -*-
"""
《执辔》第三篇扉页公式图：Agent = Model + Harness
御者蓝图体系 · 出版版（纸白底，纸书印刷友好）
布局：朱印「执辔」→ 公式主体（三词标注）→ 橙色分隔 → 核心命题
图内四不放：无图注、无编号、无来源、无章节引用（题注由 Markdown 层承担）
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images" / "part3_formula.png"

# ---- 调色板（出版版纸白）----
PAPER = "#FAFAF8"; INK = "#1A1A1A"; GRAY = "#6E747E"
ORANGE = "#FF7A1A"; ORANGE_DEEP = "#B45309"; BORDER = "#DDD9D0"

W = 1600

# ---- 字体：公式为纯 ASCII 可用衬线拉丁；中文一律中文字体 ----
def load_font(candidates, size):
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    raise FileNotFoundError(candidates)

SERIF_B = load_font(
    [r"C:\Windows\Fonts\timesbd.ttf", r"C:\Windows\Fonts\georgiab.ttf",
     r"C:\Windows\Fonts\times.ttf"], 120)
CJK_B = load_font([r"C:\Windows\Fonts\msyhbd.ttc"], 34)
CJK_B2 = load_font([r"C:\Windows\Fonts\msyhbd.ttc"], 40)

def center(d, text, y, font, color, x0=0, x1=W):
    w = d.textlength(text, font=font)
    d.text(((x0 + x1) / 2 - w / 2, y), text, font=font, fill=color)

# ---- 画布（先渲染后按内容定高）----
H = 860
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- 双线书衣框 ----
d.rectangle([40, 40, W - 40, H - 40], outline=INK, width=2)
d.rectangle([56, 56, W - 56, H - 56], outline=BORDER, width=1)
# 四角橙色刻度（装裱点睛，不喧宾）
tick = 26
for cx, cy, dx, dy in [(40, 40, 1, 1), (W - 40, 40, -1, 1),
                       (40, H - 40, 1, -1), (W - 40, H - 40, -1, -1)]:
    d.line([(cx, cy), (cx + dx * tick, cy)], fill=ORANGE, width=4)
    d.line([(cx, cy), (cx, cy + dy * tick)], fill=ORANGE, width=4)

# ---- 朱印「执辔」（上置，竖排二字）----
seal_w, seal_h = 96, 168
sx = (W - seal_w) / 2; sy = 108
d.rounded_rectangle([sx, sy, sx + seal_w, sy + seal_h], radius=10, fill=ORANGE)
d.rounded_rectangle([sx + 8, sy + 8, sx + seal_w - 8, sy + seal_h - 8],
                    radius=6, outline="#FAFAF8", width=2)
seal_f = load_font([r"C:\Windows\Fonts\msyhbd.ttc"], 52)
for i, ch in enumerate("执辔"):
    w = d.textlength(ch, font=seal_f)
    d.text(((W - w) / 2, sy + 22 + i * 62), ch, font=seal_f, fill="#FAFAF8")

# ---- 公式主体（分词排版，便于下方标注对位）----
tokens = ["Agent", "=", "Model", "+", "Harness"]
gap = 44
widths = [d.textlength(t, font=SERIF_B) for t in tokens]
total = sum(widths) + gap * (len(tokens) - 1)
fx = (W - total) / 2
fy = 360
centers = {}
x = fx
for t, w in zip(tokens, widths):
    d.text((x, fy), t, font=SERIF_B, fill=INK)
    centers[t] = x + w / 2
    x += w + gap

# ---- 分词标注：细线引下 + 中文小注 ----
labels = {"Agent": "智能体", "Model": "模型：提供智能", "Harness": "运行框架：驾驭落地"}
label_y = fy + 168
for tok, lab in labels.items():
    cx = centers[tok]
    d.line([(cx, fy + 128), (cx, label_y - 12)], fill=GRAY, width=2)
    d.ellipse([cx - 3, fy + 125, cx + 3, fy + 131], fill=GRAY)
    lw = d.textlength(lab, font=CJK_B)
    d.text((cx - lw / 2, label_y), lab, font=CJK_B, fill=INK)

# ---- 橙色短分隔线 ----
div_y = label_y + 96
d.line([(W - 180) / 2, div_y, (W + 180) / 2, div_y], fill=ORANGE, width=4)

# ---- 核心命题 ----
prop = "模型决定智能的基础，Harness 决定智能如何进入真实世界"
center(d, prop, div_y + 36, CJK_B2, INK)

# ---- 校验：内容底边 + 间距 < 画布 ----
assert div_y + 36 + 60 < H - 56, f"内容超出内框：{div_y + 96} vs {H - 56}"

img.save(OUT)
print(f"OK -> {OUT}  ({W}x{H})")
