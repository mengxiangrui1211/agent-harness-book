#!/usr/bin/env python3
"""《执辔》图 1-1：从 Chatbot 到 Agent 的两道门槛（出版版，纸白底）。

布局：水平三节点（对话 → 行动 → 可靠交付），两道橙色门槛
（行动接口 / 运行系统）。按 book-plate-design skill：
无图注/编号/章节引用入图；中文用中文字体；textlength 居中。
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images" / "thresholds.png"
W, H = 1700, 1000

PAPER = "#FFFFFF"
INK = "#1A1A1A"
GRAY = "#6E747E"
FAINT = "#9AA0A8"
ORANGE = "#FF7A1A"
ORANGE_DEEP = "#B45309"
CARD = "#FFFFFF"
BORDER = "#DDD9D0"

F_CN_HEAVY = r"C:\Windows\Fonts\msyhbd.ttc"
F_CN_LIGHT = r"C:\Windows\Fonts\Deng.ttf"


def center(d, text, y, font, color, x0=0, x1=W):
    w = d.textlength(text, font=font)
    d.text(((x0 + x1) / 2 - w / 2, y), text, font=font, fill=color)


def arrow_h(d, x0, x1, y):
    d.line([(x0, y), (x1 - 12, y)], fill=ORANGE, width=3)
    d.polygon([(x1 - 14, y - 8), (x1 - 14, y + 8), (x1, y)], fill=ORANGE)


def card(d, box, stage, title, sub):
    d.rounded_rectangle(box, radius=14, fill=CARD, outline=BORDER, width=2)
    cx = (box[0] + box[2]) / 2
    f_stage = ImageFont.truetype(F_CN_LIGHT, 26)
    center(d, stage, 330, f_stage, ORANGE_DEEP, x0=box[0], x1=box[2])
    f_title = ImageFont.truetype(F_CN_HEAVY, 48)
    center(d, title, 372, f_title, INK, x0=box[0], x1=box[2])
    f_sub = ImageFont.truetype(F_CN_LIGHT, 28)
    center(d, sub, 470, f_sub, GRAY, x0=box[0], x1=box[2])


def gate(d, cx, name, items):
    """门槛：双门柱 + 顶梁；名称在门柱上方，清单在下方。"""
    top, bottom = 300, 600
    for gx in (cx - 26, cx + 26):
        d.rectangle([gx - 5, top, gx + 5, bottom], fill=ORANGE)
    d.rectangle([cx - 34, top - 14, cx + 34, top - 4], fill=ORANGE)
    f_gate = ImageFont.truetype(F_CN_HEAVY, 34)
    center(d, name, 222, f_gate, ORANGE_DEEP, x0=cx - 200, x1=cx + 200)
    f_item = ImageFont.truetype(F_CN_LIGHT, 26)
    y = 640
    for it in items:
        center(d, it, y, f_item, GRAY, x0=cx - 180, x1=cx + 180)
        y += 42


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # 三节点
    card(d, [110, 300, 470, 620], "第一阶段", "对话", "输入问题 → 模型生成回答")
    card(d, [700, 300, 1060, 620], "第二阶段", "行动", "模型 → 工具 → 外部环境")
    card(d, [1310, 300, 1620, 620], "目标", "可靠交付", "做得对 · 稳 · 可控")

    # 两道门槛
    gate(d, 585, "门槛一 · 行动接口",
         ["Tool Use", "Computer Use", "API", "MCP"])
    gate(d, 1185, "门槛二 · 运行系统",
         ["Agent Loop", "Context", "Permissions", "Memory", "Recovery", "Evaluation"])

    # 水平箭头（节点 → 门槛 → 节点）
    MID = 460
    arrow_h(d, 470, 552, MID)
    arrow_h(d, 618, 700, MID)
    arrow_h(d, 1060, 1155, MID)
    arrow_h(d, 1218, 1310, MID)

    # 底部注释（正文级短语，非图注）
    f_note = ImageFont.truetype(F_CN_LIGHT, 28)
    center(d, "两道门槛对应两个不同的问题：模型如何获得行动能力，行动如何被可靠组织",
           940, f_note, FAINT)

    img.save(OUT, "PNG")
    print(f"saved: {OUT}")


if __name__ == "__main__":
    main()
