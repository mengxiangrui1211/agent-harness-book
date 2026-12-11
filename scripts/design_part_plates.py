# -*- coding: utf-8 -*-
"""
《执辔》六篇扉页图版（除第三篇公式图外的五篇，统一模板）
御者蓝图体系 · 出版版（纸白底）。统一元素：朱印「执辔」上置 + 双线书衣框 + 四角橙刻度
每篇：英文题眼大字（纯 ASCII 衬线）→ 下引中文标注 → 橙色分隔 → 篇命题
图内四不放：无图注、无编号、无来源、无章节引用
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PAPER = "#FAFAF8"; INK = "#1A1A1A"; GRAY = "#6E747E"
ORANGE = "#FF7A1A"; BORDER = "#DDD9D0"

W = 1600; H = 860

def load_font(candidates, size):
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    raise FileNotFoundError(candidates)

SERIF_B = load_font(
    [r"C:\Windows\Fonts\timesbd.ttf", r"C:\Windows\Fonts\georgiab.ttf",
     r"C:\Windows\Fonts\times.ttf"], 132)
CJK_B = load_font([r"C:\Windows\Fonts\msyhbd.ttc"], 34)
CJK_B2 = load_font([r"C:\Windows\Fonts\msyhbd.ttc"], 40)
SEAL_F = load_font([r"C:\Windows\Fonts\msyhbd.ttc"], 52)

def center(d, text, y, font, color, x0=0, x1=W):
    w = d.textlength(text, font=font)
    d.text(((x0 + x1) / 2 - w / 2, y), text, font=font, fill=color)

def make_plate(keyword, gloss, prop, out_name):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # 双线书衣框 + 四角橙刻度
    d.rectangle([40, 40, W - 40, H - 40], outline=INK, width=2)
    d.rectangle([56, 56, W - 56, H - 56], outline=BORDER, width=1)
    tick = 26
    for cx, cy, dx, dy in [(40, 40, 1, 1), (W - 40, 40, -1, 1),
                           (40, H - 40, 1, -1), (W - 40, H - 40, -1, -1)]:
        d.line([(cx, cy), (cx + dx * tick, cy)], fill=ORANGE, width=4)
        d.line([(cx, cy), (cx, cy + dy * tick)], fill=ORANGE, width=4)

    # 朱印「执辔」（竖排二字）
    seal_w, seal_h = 96, 168
    sx = (W - seal_w) / 2; sy = 108
    d.rounded_rectangle([sx, sy, sx + seal_w, sy + seal_h], radius=10, fill=ORANGE)
    d.rounded_rectangle([sx + 8, sy + 8, sx + seal_w - 8, sy + seal_h - 8],
                        radius=6, outline="#FAFAF8", width=2)
    for i, ch in enumerate("执辔"):
        w = d.textlength(ch, font=SEAL_F)
        d.text(((W - w) / 2, sy + 22 + i * 62), ch, font=SEAL_F, fill="#FAFAF8")

    # 英文题眼大字（纯 ASCII，衬线）
    kw = keyword.upper()
    fy = 360
    kw_w = d.textlength(kw, font=SERIF_B)
    assert kw_w < W - 200, f"题眼过宽: {kw}"
    d.text(((W - kw_w) / 2, fy), kw, font=SERIF_B, fill=INK)

    # 下引中文标注
    cx = W / 2
    label_y = fy + 172
    d.line([(cx, fy + 132), (cx, label_y - 12)], fill=GRAY, width=2)
    d.ellipse([cx - 3, fy + 129, cx + 3, fy + 135], fill=GRAY)
    lw = d.textlength(gloss, font=CJK_B)
    d.text((cx - lw / 2, label_y), gloss, font=CJK_B, fill=INK)

    # 橙色短分隔线
    div_y = label_y + 96
    d.line([(W - 180) / 2, div_y, (W + 180) / 2, div_y], fill=ORANGE, width=4)

    # 篇命题
    center(d, prop, div_y + 36, CJK_B2, INK)

    assert div_y + 36 + 60 < H - 56, f"内容超出内框: {out_name}"
    out = ROOT / "docs" / "images" / out_name
    img.save(out)
    print(f"OK -> {out.name}")

PLATES = [
    ("Origin",   "源起", "缰绳不是凭空发明，而是从历史中长出",            "part1_origin.png"),
    ("Anatomy",  "解剖", "模型决定智能的上限，Harness 决定智能能否落地",  "part2_anatomy.png"),
    ("Frontier", "边界", "Agent 变多、任务变长，驾驭随之升级",            "part4_frontier.png"),
    ("Build",    "构建", "读懂一台 Harness，然后亲手造一台",              "part5_build.png"),
    ("Horizon",  "远望", "当模型不再稀缺，驾驭就是竞争力",                "part6_horizon.png"),
]
for kw, gloss, prop, name in PLATES:
    make_plate(kw, gloss, prop, name)
