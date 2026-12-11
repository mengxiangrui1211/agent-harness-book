#!/usr/bin/env python3
"""《执辔》图版 12-2：Skill 的上下文生命周期（元数据 → 激活 → 驻留 → 压缩重附）。

御者蓝图出版版：纸白底、黑字、橙强调。数字为官方文档口径的示意标注。
输出 docs/images/skill_lifecycle.png。
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images" / "skill_lifecycle.png"
W = 1600

PAPER = "#FFFFFF"
INK = "#1A1A1A"
GRAY = "#6E747E"
ORANGE = "#FF7A1A"
ORANGE_DEEP = "#B45309"
TINT = "#FFF4E8"
SUMMARY = "#EFEDE8"   # 压缩摘要块的灰底
BORDER = "#DDD9D0"

F_CN_HEAVY = r"C:\Windows\Fonts\msyhbd.ttc"
F_CN_LIGHT = r"C:\Windows\Fonts\Deng.ttf"

M = 140
LABEL_X = M
LABEL_W = 130
BAR_X = M + LABEL_W + 30
BAR_W = W - M - BAR_X


def center(d, text, y, font, color, x0=0, x1=W):
    w = d.textlength(text, font=font)
    d.text(((x0 + x1) / 2 - w / 2, y), text, font=font, fill=color)


def meta_blocks(d, y, n, h=40):
    """一排小元数据块。"""
    bw = 90
    gap = 10
    for i in range(n):
        x = BAR_X + (bw + gap) * i
        d.rounded_rectangle([x, y, x + bw, y + h], radius=6,
                            fill=PAPER, outline=BORDER, width=2)
    return BAR_X + (bw + gap) * n


def main():
    f_title = ImageFont.truetype(F_CN_HEAVY, 52)
    f_stage = ImageFont.truetype(F_CN_HEAVY, 36)
    f_note = ImageFont.truetype(F_CN_LIGHT, 26)
    f_block = ImageFont.truetype(F_CN_LIGHT, 25)

    img = Image.new("RGB", (W, 940), PAPER)
    d = ImageDraw.Draw(img)

    y = 80
    center(d, "Skill 的上下文生命周期", y, f_title, INK)
    y += 100

    # ---- 阶段一：启动 ----
    d.text((LABEL_X, y + 4), "启动", font=f_stage, fill=INK)
    meta_blocks(d, y, 10)
    center(d, "全部 Skill 元数据常驻（约 100 token/个）", y + 46, f_note, GRAY,
           x0=BAR_X, x1=BAR_X + BAR_W)
    y += 110

    # ---- 阶段二：激活 ----
    d.text((LABEL_X, y + 60), "激活", font=f_stage, fill=INK)
    meta_blocks(d, y, 4)
    bx = BAR_X + 20
    bw = 640
    d.rounded_rectangle([bx, y + 46, bx + bw, y + 156], radius=10,
                        fill=TINT, outline=ORANGE, width=3)
    center(d, "SKILL.md 正文整块进入（建议 ≤5000 token）", y + 88, f_block,
           ORANGE_DEEP, x0=bx, x1=bx + bw)
    y += 180

    # ---- 阶段三：驻留 ----
    d.text((LABEL_X, y + 60), "驻留", font=f_stage, fill=INK)
    meta_blocks(d, y, 4)
    bx = BAR_X + 20
    d.rounded_rectangle([bx, y + 46, bx + bw, y + 156], radius=10,
                        fill=TINT, outline=ORANGE, width=3)
    center(d, "正文持续占用后续每一轮对话", y + 88, f_block, ORANGE_DEEP,
           x0=bx, x1=bx + bw)
    d.text((bx + bw + 24, y + 88), "直到会话结束", font=f_note, fill=ORANGE_DEEP)
    y += 180

    # ---- 阶段四：压缩 ----
    d.text((LABEL_X, y + 60), "压缩", font=f_stage, fill=INK)
    # 摘要块
    sx = BAR_X + 20
    sw = 420
    d.rounded_rectangle([sx, y + 46, sx + sw, y + 156], radius=10,
                        fill=SUMMARY, outline=BORDER, width=2)
    center(d, "对话压缩为摘要", y + 88, f_block, GRAY, x0=sx, x1=sx + sw)
    # 重附块
    rx = sx + sw + 30
    rw = 560
    d.rounded_rectangle([rx, y + 46, rx + rw, y + 156], radius=10,
                        fill=TINT, outline=ORANGE, width=3)
    center(d, "重附最近一次调用", y + 88, f_block, ORANGE_DEEP, x0=rx, x1=rx + rw)
    center(d, "每 Skill 前 5000 token · 合计约 25000 token 预算",
           y + 168, f_note, GRAY, x0=BAR_X, x1=BAR_X + BAR_W)
    y += 230

    assert y < 940, f"底部溢出：{y}"
    img.save(OUT, "PNG")
    print(f"saved: {OUT} (content bottom {y})")


if __name__ == "__main__":
    main()
