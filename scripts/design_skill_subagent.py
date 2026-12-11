#!/usr/bin/env python3
"""《执辔》图版 12-3：Skill 与 Subagent 的两种组合方式。

方式 A：Skill 发起独立上下文（context: fork）；方式 B：Subagent 预加载 Skill。
机制示意，配置细节以官方文档为准（声明由题注承担，图内不放注释编号）。
输出 docs/images/skill_subagent.png。
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images" / "skill_subagent.png"
W = 1600

PAPER = "#FFFFFF"
INK = "#1A1A1A"
GRAY = "#6E747E"
ORANGE = "#FF7A1A"
ORANGE_DEEP = "#B45309"
TINT = "#FFF4E8"
SUB_BG = "#EFEDE8"   # Subagent 上下文浅灰底
BORDER = "#DDD9D0"

F_CN_HEAVY = r"C:\Windows\Fonts\msyhbd.ttc"
F_CN_LIGHT = r"C:\Windows\Fonts\Deng.ttf"

M = 140


def center(d, text, y, font, color, x0=0, x1=W):
    w = d.textlength(text, font=font)
    d.text(((x0 + x1) / 2 - w / 2, y), text, font=font, fill=color)


def node(d, x, y, w, h, text, font, fill, outline, tcolor, width=3):
    d.rounded_rectangle([x, y, x + w, y + h], radius=12, fill=fill,
                        outline=outline, width=width)
    lines = text.split("\n")
    lh = h // (len(lines) + 1)
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=font)
        d.text((x + w / 2 - tw / 2, y + lh * (i + 1) - lh / 2), ln,
               font=font, fill=tcolor)


def arrow_down(d, x, y0, y1):
    d.line([x, y0, x, y1 - 12], fill=ORANGE, width=4)
    d.polygon([(x - 10, y1 - 16), (x + 10, y1 - 16), (x, y1)], fill=ORANGE)


def main():
    f_title = ImageFont.truetype(F_CN_HEAVY, 52)
    f_head = ImageFont.truetype(F_CN_HEAVY, 38)
    f_node = ImageFont.truetype(F_CN_LIGHT, 26)
    f_small = ImageFont.truetype(F_CN_LIGHT, 24)

    img = Image.new("RGB", (W, 730), PAPER)
    d = ImageDraw.Draw(img)

    y = 80
    center(d, "Skill 与 Subagent 的两种组合方式", y, f_title, INK)
    y += 110

    half = (W - M * 2 - 80) // 2
    ax = M
    bx = M + half + 80

    # ---- 方式 A：Skill 发起独立上下文 ----
    center(d, "方式 A　Skill 发起独立上下文", y, f_head, INK, x0=ax, x1=ax + half)
    ya = y + 62
    node(d, ax + 40, ya, half - 80, 76, "主对话触发 Skill", f_node, PAPER, BORDER, INK, 2)
    arrow_down(d, ax + half // 2, ya + 76, ya + 122)
    node(d, ax + 40, ya + 122, half - 80, 76, "Skill（context: fork）", f_node, TINT, ORANGE, ORANGE_DEEP)
    # 独立上下文框
    d.rounded_rectangle([ax + 20, ya + 220, ax + half - 20, ya + 400], radius=14,
                        fill=SUB_BG, outline=BORDER, width=2)
    center(d, "独立 Subagent 上下文", ya + 240, f_node, GRAY, x0=ax, x1=ax + half)
    node(d, ax + 60, ya + 292, half - 120, 64, "Skill 内容在此执行", f_node, PAPER, ORANGE, ORANGE_DEEP, 2)
    center(d, "主对话只回收结果摘要", ya + 420, f_small, GRAY, x0=ax, x1=ax + half)

    # ---- 方式 B：Subagent 预加载 Skill ----
    center(d, "方式 B　Subagent 预加载 Skill", y, f_head, INK, x0=bx, x1=bx + half)
    yb = y + 62
    node(d, bx + 40, yb, half - 80, 76, "主 Agent 委派任务", f_node, PAPER, BORDER, INK, 2)
    arrow_down(d, bx + half // 2, yb + 76, yb + 122)
    # 独立上下文框
    d.rounded_rectangle([bx + 20, yb + 122, bx + half - 20, yb + 400], radius=14,
                        fill=SUB_BG, outline=BORDER, width=2)
    center(d, "Subagent 启动即预加载指定 Skills", yb + 142, f_node, GRAY, x0=bx, x1=bx + half)
    node(d, bx + 60, yb + 196, half - 120, 64, "领域知识（Skills）", f_node, TINT, ORANGE, ORANGE_DEEP, 2)
    node(d, bx + 60, yb + 284, half - 120, 64, "执行任务", f_node, PAPER, ORANGE, ORANGE_DEEP, 2)
    center(d, "专业知识留在执行者上下文中", yb + 420, f_small, GRAY, x0=bx, x1=bx + half)

    assert yb + 450 < 730, f"底部溢出：{yb + 450}"
    img.save(OUT, "PNG")
    print(f"saved: {OUT}")


if __name__ == "__main__":
    main()
