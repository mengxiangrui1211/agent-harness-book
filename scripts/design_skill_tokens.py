#!/usr/bin/env python3
"""《执辔》图版 12-1：同一个任务，两种付账方式（常驻注入 vs 渐进式披露）。

御者蓝图出版版：纸白底、黑字、橙强调。示意比例，不代表实际 token 数
（比例声明由 Markdown 题注承担，图内不放注释与编号）。
输出 docs/images/skill_tokens.png。
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images" / "skill_tokens.png"
W = 1600

PAPER = "#FFFFFF"
INK = "#1A1A1A"
GRAY = "#6E747E"
ORANGE = "#FF7A1A"
ORANGE_DEEP = "#B45309"
TINT_A = "#FBE9E0"   # 方案 A 重付账：较深的橙调
TINT_B = "#FFF4E8"   # 方案 B 轻付账
BORDER = "#DDD9D0"

F_CN_HEAVY = r"C:\Windows\Fonts\msyhbd.ttc"
F_CN_LIGHT = r"C:\Windows\Fonts\Deng.ttf"

M = 140
LABEL_X = M            # 任务标签列左界
LABEL_W = 150          # 任务标签列宽
BAR_X = M + LABEL_W + 30
BAR_W = W - M - BAR_X


def center(d, text, y, font, color, x0=0, x1=W):
    w = d.textlength(text, font=font)
    d.text(((x0 + x1) / 2 - w / 2, y), text, font=font, fill=color)


def main():
    f_title = ImageFont.truetype(F_CN_HEAVY, 52)
    f_head = ImageFont.truetype(F_CN_HEAVY, 40)
    f_task = ImageFont.truetype(F_CN_HEAVY, 30)
    f_block = ImageFont.truetype(F_CN_LIGHT, 26)
    f_note = ImageFont.truetype(F_CN_LIGHT, 24)

    img = Image.new("RGB", (W, 1180), PAPER)
    d = ImageDraw.Draw(img)

    # ---- 图内标题 ----
    y = 80
    center(d, "同一个任务，两种付账方式", y, f_title, INK)
    y += 100

    # 条块高度按示意 token 成本比例绘制：A 全额（高），B 元数据（细）
    row_a = 110
    row_meta = 44
    gap = 30

    # ---- 方案 A：常驻注入 ----
    d.text((M, y), "方案 A　每次把完整流程贴给 Agent", font=f_head, fill=INK)
    y += 64
    for t in (1, 2, 3):
        cy = y + (row_a + gap) * (t - 1)
        d.text((LABEL_X, cy + row_a // 2 - 18), f"任务 {t}", font=f_task, fill=GRAY)
        d.rounded_rectangle([BAR_X, cy, BAR_X + BAR_W, cy + row_a],
                            radius=12, fill=TINT_A, outline=ORANGE, width=3)
        center(d, "完整流程全文（每次全额支付）", cy + row_a // 2 - 16, f_block,
               ORANGE_DEEP, x0=BAR_X, x1=BAR_X + BAR_W)
    y += (row_a + gap) * 3 + 56

    # ---- 方案 B：渐进式披露 ----
    d.text((M, y), "方案 B　渐进式披露（Skill）", font=f_head, fill=INK)
    y += 64
    meta_txt = "元数据常驻（几十 token）"

    # 任务 1：仅元数据（细条）
    d.text((LABEL_X, y + 8), "任务 1", font=f_task, fill=GRAY)
    d.rounded_rectangle([BAR_X, y, BAR_X + BAR_W, y + row_meta], radius=8,
                        fill=PAPER, outline=BORDER, width=2)
    center(d, meta_txt, y + 9, f_block, GRAY, x0=BAR_X, x1=BAR_X + BAR_W)
    y += row_meta + gap

    # 任务 2：元数据 + 正文（匹配后加载）+ references（按需）
    d.text((LABEL_X, y + 8), "任务 2", font=f_task, fill=GRAY)
    d.rounded_rectangle([BAR_X, y, BAR_X + BAR_W, y + row_meta], radius=8,
                        fill=PAPER, outline=BORDER, width=2)
    center(d, "元数据（几十 token）", y + 9, f_block, GRAY,
           x0=BAR_X, x1=BAR_X + BAR_W)
    y += row_meta + 22
    bx = BAR_X + 60
    bw = 560
    d.rounded_rectangle([bx, y, bx + bw, y + 70], radius=10,
                        fill=TINT_B, outline=ORANGE, width=3)
    center(d, "SKILL.md 正文（匹配后加载）", y + 21, f_block, ORANGE_DEEP,
           x0=bx, x1=bx + bw)
    rx = bx + bw + 30
    rw = 420
    d.rounded_rectangle([rx, y, rx + rw, y + 46], radius=8,
                        fill=TINT_B, outline=ORANGE, width=3)
    center(d, "references/（按需读取）", y + 10, f_block, ORANGE_DEEP,
           x0=rx, x1=rx + rw)
    y += 70 + gap + 14

    # 任务 3：仅元数据（细条）
    d.text((LABEL_X, y + 8), "任务 3", font=f_task, fill=GRAY)
    d.rounded_rectangle([BAR_X, y, BAR_X + BAR_W, y + row_meta], radius=8,
                        fill=PAPER, outline=BORDER, width=2)
    center(d, meta_txt, y + 9, f_block, GRAY, x0=BAR_X, x1=BAR_X + BAR_W)
    y += row_meta + 50

    # 底部留白
    assert y < 1180, f"底部溢出：{y}"
    img.save(OUT, "PNG")
    print(f"saved: {OUT} (content bottom {y})")


if __name__ == "__main__":
    main()
