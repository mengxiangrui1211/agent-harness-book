#!/usr/bin/env python3
"""《执辔》图版 10-1：Claude Code Harness 核心组件总览（第三篇统一架构图）。

结构（依据 GPT 对第三篇目录的评审建议，御者蓝图样式重绘）：
  核心运行架构（Agent Loop · Runtime · Orchestration）
    └ 六大组件：CLAUDE.md / Skills / MCP / Hooks / Subagents / Plugins
  支撑层：Permissions & Execution、Session & Memory

章节编号不入图（四不放），篇章映射由正文与题注承担。
输出 docs/images/cc_architecture.png。
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images" / "cc_architecture.png"
W = 1600

PAPER = "#FFFFFF"
INK = "#1A1A1A"
GRAY = "#6E747E"
ORANGE = "#FF7A1A"
ORANGE_DEEP = "#B45309"
TINT = "#FFF4E8"       # 支撑层浅橙底（纸书印刷友好）
CARD = "#FFFFFF"
BORDER = "#DDD9D0"

F_CN_HEAVY = r"C:\Windows\Fonts\msyhbd.ttc"   # 中文粗体（含 ASCII，卡片名混排安全）
F_CN_LIGHT = r"C:\Windows\Fonts\Deng.ttf"

M = 150
CW = W - M * 2


def center(d, text, y, font, color, x0=0, x1=W):
    w = d.textlength(text, font=font)
    d.text(((x0 + x1) / 2 - w / 2, y), text, font=font, fill=color)


def card(d, box, highlight=False, fill=CARD):
    d.rounded_rectangle(box, radius=16, fill=fill,
                        outline=ORANGE if highlight else BORDER,
                        width=3 if highlight else 2)


def left_accent(d, box):
    """支撑层卡片：浅橙底 + 左侧橙色竖条。"""
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=16, fill=TINT, outline=BORDER, width=2)
    d.rounded_rectangle([x0, y0, x0 + 10, y1], radius=5, fill=ORANGE)


def main():
    f_title = ImageFont.truetype(F_CN_HEAVY, 60)
    f_band = ImageFont.truetype(F_CN_HEAVY, 50)
    f_band_sub = ImageFont.truetype(F_CN_LIGHT, 30)
    f_name = ImageFont.truetype(F_CN_HEAVY, 46)
    f_cap = ImageFont.truetype(F_CN_LIGHT, 28)

    img = Image.new("RGB", (W, 1400), PAPER)
    d = ImageDraw.Draw(img)

    # ---- 图内标题 ----
    y = 90
    center(d, "Claude Code Harness 核心组件", y, f_title, INK)
    y += 110

    # ---- 层一：核心运行架构（橙框高亮）----
    band_h = 180
    card(d, [M, y, W - M, y + band_h], highlight=True)
    center(d, "Claude Code 核心运行架构", y + 40, f_band, ORANGE_DEEP)
    center(d, "Agent Loop · Runtime · Orchestration", y + 118, f_band_sub, GRAY)
    y += band_h + 36

    # ---- 层二：六大组件 2×3 ----
    gap = 32
    card_w = (CW - gap) // 2
    card_h = 160
    comps = [
        ("CLAUDE.md", "项目上下文"),
        ("Skills", "专业能力"),
        ("MCP", "外部连接"),
        ("Hooks", "事件驱动"),
        ("Subagents", "任务委派"),
        ("Plugins", "能力封装"),
    ]
    for i, (name, cap) in enumerate(comps):
        cx = M + (card_w + gap) * (i % 2)
        cy = y + (card_h + gap) * (i // 2)
        box = [cx, cy, cx + card_w, cy + card_h]
        card(d, box)
        center(d, name, cy + 34, f_name, INK, x0=cx, x1=cx + card_w)
        center(d, cap, cy + 104, f_cap, GRAY, x0=cx, x1=cx + card_w)
    y += card_h * 3 + gap * 2 + 36

    # ---- 层三：Permissions & Execution ----
    band_h = 140
    left_accent(d, [M, y, W - M, y + band_h])
    center(d, "Permissions & Execution", y + 22, f_name, INK)
    center(d, "权限控制 · 执行环境 · 安全边界", y + 88, f_cap, GRAY)
    y += band_h + 32

    # ---- 层四：Session & Memory ----
    left_accent(d, [M, y, W - M, y + band_h])
    center(d, "Session & Memory", y + 22, f_name, INK)
    center(d, "会话状态 · 信息持久化 · 长时间运行", y + 88, f_cap, GRAY)
    y += band_h

    assert y + 90 < 1400, f"底部溢出：内容底边 {y} 超出画布"
    img.save(OUT, "PNG")
    print(f"saved: {OUT} (content bottom {y})")


if __name__ == "__main__":
    main()
