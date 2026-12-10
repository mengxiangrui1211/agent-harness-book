#!/usr/bin/env python3
"""《执辔》图版 0-1：全书思想结构总览（出版版，纸白底）。

设计目标：
- 纸书友好：纸白底、黑字、橙强调，无大面积铺墨；
- 信息增量：每个层级标注对应篇章，四命题标注支撑篇目——海报变地图；
- 视觉语言不变：御者蓝图（黑/纸白/橙），与封面同源。

输出 docs/images/structure.png（1600×2520）。
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images" / "structure.png"
W, H = 1600, 2520

PAPER = "#FAFAF8"     # 纸白底
INK = "#1A1A1A"       # 正文黑
GRAY = "#6E747E"      # 次级灰
FAINT = "#9AA0A8"     # 标签灰
ORANGE = "#FF7A1A"    # 橙
ORANGE_DEEP = "#B45309"  # 深橙（纸底上的文字橙）
CARD = "#FFFFFF"      # 卡片白
BORDER = "#DDD9D0"    # 卡片描边

F_CN_HEAVY = r"C:\Windows\Fonts\msyhbd.ttc"
F_CN_LIGHT = r"C:\Windows\Fonts\Deng.ttf"
FONT_DIR = Path(r"c:\Users\笑太一\.trae-cn\skills\canvas-design\canvas-fonts")
F_MONO = str(FONT_DIR / "DMMono-Regular.ttf")

M = 150            # 左右外边距
CW = W - M * 2     # 内容宽


def center(d, text, y, font, color, x0=0, x1=W):
    w = d.textlength(text, font=font)
    d.text(((x0 + x1) / 2 - w / 2, y), text, font=font, fill=color)


def arrow(d, x, y0, y1):
    d.line([(x, y0), (x, y1 - 14)], fill=ORANGE, width=3)
    d.polygon([(x - 9, y1 - 16), (x + 9, y1 - 16), (x, y1)], fill=ORANGE)
    d.ellipse([x - 4, y0 - 4, x + 4, y0 + 4], fill=ORANGE)


def tag_right(d, text, y, font, color=ORANGE_DEEP):
    w = d.textlength(text, font=font)
    x = W - M - w - 26
    d.rounded_rectangle([x - 14, y - 8, x + w + 14, y + 40], radius=16,
                        outline=ORANGE, width=2)
    d.text((x, y + 2), text, font=font, fill=color)
    return y


def card(d, box, highlight=False):
    d.rounded_rectangle(box, radius=16, fill=CARD,
                        outline=ORANGE if highlight else BORDER,
                        width=3 if highlight else 2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- 图版标注 ----
    f_plate = ImageFont.truetype(F_MONO, 26)
    d.text((M + 30, 84), "PLATE No.002", font=f_plate, fill=GRAY)
    d.line([(M + 250, 100), (W - M - 270, 100)], fill=BORDER, width=1)
    d.text((W - M - 30 - d.textlength("FIGURE 0-1", font=f_plate), 84),
           "FIGURE 0-1", font=f_plate, fill=GRAY)

    # ---- 书名区 ----
    f_title = ImageFont.truetype(F_CN_HEAVY, 108)
    center(d, "《执辔》", 165, f_title, INK)
    f_sub1 = ImageFont.truetype(F_CN_HEAVY, 44)
    center(d, "Agent Harness 工程", 340, f_sub1, INK)
    f_sub2 = ImageFont.truetype(F_CN_LIGHT, 30)
    center(d, "从 Claude Code 到自主智能体工程", 408, f_sub2, GRAY)
    f_tag = ImageFont.truetype(F_MONO, 26)

    # ---- 层一：文化源头 ----
    y1 = 520
    card(d, [M, y1, W - M, y1 + 190])
    f_block = ImageFont.truetype(F_CN_HEAVY, 54)
    center(d, "文化源头：《考工记》· 百工协作", y1 + 38, f_block, INK)
    f_quote = ImageFont.truetype(F_CN_LIGHT, 32)
    center(d, "一器而工聚焉者，车为多。", y1 + 122, f_quote, GRAY)
    tag_right(d, "序言·引子｜第八节", y1 + 60, f_tag)

    arrow(d, W // 2, y1 + 210, y1 + 290)

    # ---- 层二：驾驭哲学 ----
    y2 = y1 + 310
    card(d, [M, y2, W - M, y2 + 190])
    center(d, "驾驭哲学：《执辔》· 系统驾驭", y2 + 38, f_block, INK)
    center(d, "善御马者，正衔勒，齐辔策。", y2 + 122, f_quote, GRAY)
    tag_right(d, "序言·二｜八", y2 + 60, f_tag)

    arrow(d, W // 2, y2 + 210, y2 + 290)

    # ---- 层三（橙框）：总思想 + 四命题（带支撑篇目） ----
    y3 = y2 + 310
    box_h = 640
    card(d, [M, y3, W - M, y3 + box_h], highlight=True)
    f_box_title = ImageFont.truetype(F_CN_HEAVY, 56)
    center(d, "Agent Harness 总思想", y3 + 42, f_box_title, ORANGE_DEEP)
    center(d, "从模型能力到工程能力", y3 + 122, f_box_title, INK)
    d.line([(M + 70, y3 + 226), (W - M - 70, y3 + 226)], fill=BORDER, width=1)

    # 四命题 2×2，每命题标注支撑篇目
    f_num = ImageFont.truetype(F_MONO, 30)
    f_name = ImageFont.truetype(F_CN_HEAVY, 44)
    f_sup = ImageFont.truetype(F_CN_LIGHT, 26)
    props = [("01", "能力转化", "支撑：第一 · 三 · 五篇"),
             ("02", "系统驾驭", "支撑：第四篇"),
             ("03", "系统协作", "支撑：第二 · 三篇"),
             ("04", "工程构建", "支撑：第五 · 六篇")]
    col_x = [W // 2 - 330, W // 2 + 330]
    row_y = [y3 + 270, y3 + 460]
    for idx, (num, name, sup) in enumerate(props):
        cx = col_x[idx % 2]
        cy = row_y[idx // 2]
        center(d, num, cy, f_num, ORANGE_DEEP, x0=cx - 280, x1=cx + 280)
        center(d, name, cy + 44, f_name, INK, x0=cx - 280, x1=cx + 280)
        center(d, sup, cy + 106, f_sup, GRAY, x0=cx - 280, x1=cx + 280)

    arrow(d, W // 2, y3 + box_h + 25, y3 + box_h + 110)

    # ---- 层四：技术实践 ----
    y4 = y3 + box_h + 140
    card(d, [M, y4, W - M, y4 + 190])
    center(d, "技术实践：Claude Code", y4 + 38, f_block, INK)
    center(d, "研究 · 拆解 · 实践 · 构建", y4 + 122, f_quote, GRAY)
    tag_right(d, "第三篇｜第五篇", y4 + 60, f_tag)

    arrow(d, W // 2, y4 + 210, y4 + 290)

    # ---- 层五（收束）：自主智能体工程 ----
    y5 = y4 + 310
    card(d, [M, y5, W - M, y5 + 190])
    center(d, "自主智能体工程", y5 + 38, f_block, INK)
    center(d, "从工具使用者，到 Harness 构建者", y5 + 122, f_quote, GRAY)
    tag_right(d, "第六篇", y5 + 60, f_tag)

    # ---- 图注 ----
    f_cap = ImageFont.truetype(F_CN_LIGHT, 28)
    center(d, "图 0-1　全书思想结构总览（层级 → 对应篇章）", y5 + 240, f_cap, GRAY)

    img.save(OUT, "PNG")
    print(f"saved: {OUT}")


if __name__ == "__main__":
    main()
