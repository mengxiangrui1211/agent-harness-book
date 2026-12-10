#!/usr/bin/env python3
"""《执辔》图版 0-1：全书思想结构总览。

御者蓝图视觉语言（黑/纸白/橙），与封面同源。
自上而下：书名 → 文化源头（考工记）→ 驾驭哲学（执辔）
→ Agent Harness 总思想（四命题）→ 技术实践（Claude Code）→ 自主智能体工程。

输出 docs/images/structure.png（1500×2360）。
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images" / "structure.png"
W, H = 1500, 2620

INK = "#0A0A0B"        # 底色
CARD = "#141518"       # 卡片底
BORDER = "#2A2D33"     # 卡片描边
WHITE = "#E8E6E1"      # 纸白
GRAY = "#8A8F98"       # 次级灰
FAINT = "#4A4F58"      # 标签灰
ORANGE = "#FF7A1A"     # 唯一的炽热

F_CN_HEAVY = r"C:\Windows\Fonts\msyhbd.ttc"
F_CN_LIGHT = r"C:\Windows\Fonts\Deng.ttf"
FONT_DIR = Path(r"c:\Users\笑太一\.trae-cn\skills\canvas-design\canvas-fonts")
F_MONO = str(FONT_DIR / "DMMono-Regular.ttf")


def center(d, text, y, font, color, x0=0, x1=W):
    w = d.textlength(text, font=font)
    d.text(((x0 + x1) / 2 - w / 2, y), text, font=font, fill=color)
    return d.textbbox((0, 0), text, font=font)[3] - d.textbbox((0, 0), text, font=font)[1]


def label_cn(d, text, y, font, color, x0=0, x1=W):
    """中文标签渲染（Deng 等中文字体），居中。"""
    center(d, text, y, font, color, x0=x0, x1=x1)


def arrow(d, x, y0, y1):
    d.line([(x, y0), (x, y1 - 14)], fill=ORANGE, width=3)
    d.polygon([(x - 9, y1 - 16), (x + 9, y1 - 16), (x, y1)], fill=ORANGE)
    d.ellipse([x - 4, y0 - 4, x + 4, y0 + 4], fill=ORANGE)


def rounded(d, box, radius, fill=None, outline=None, width=2):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def main():
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)

    # ---- 图版标注 ----
    f_plate = ImageFont.truetype(F_MONO, 26)
    d.text((110, 84), "PLATE No.002", font=f_plate, fill=GRAY)
    d.line([(340, 100), (W - 110 - 320, 100)], fill=BORDER, width=1)
    d.text((W - 110 - d.textlength("FIGURE 0-1", font=f_plate), 84), "FIGURE 0-1", font=f_plate, fill=GRAY)

    # ---- 书名区 ----
    f_title = ImageFont.truetype(F_CN_HEAVY, 112)
    center(d, "《执辔》", 170, f_title, WHITE)
    f_sub1 = ImageFont.truetype(F_CN_HEAVY, 46)
    center(d, "Agent Harness 工程", 360, f_sub1, WHITE)
    f_sub2 = ImageFont.truetype(F_CN_LIGHT, 30)
    center(d, "从 Claude Code 到自主智能体工程", 432, f_sub2, GRAY)

    # 分隔线（中心橙点）
    d.line([(280, 520), (W - 280, 520)], fill=BORDER, width=1)
    d.ellipse([W // 2 - 5, 515, W // 2 + 5, 525], fill=ORANGE)

    # ---- 块一：文化源头 ----
    f_tag = ImageFont.truetype(F_CN_LIGHT, 28)
    label_cn(d, "— 文化源头 —", 590, f_tag, FAINT)
    f_block = ImageFont.truetype(F_CN_HEAVY, 56)
    center(d, "《考工记》· 百工协作", 650, f_block, WHITE)
    f_quote = ImageFont.truetype(F_CN_LIGHT, 32)
    center(d, "一器而工聚焉者，车为多。", 740, f_quote, GRAY)

    arrow(d, W // 2, 810, 900)

    # ---- 块二：驾驭哲学 ----
    label_cn(d, "— 驾驭哲学 —", 930, f_tag, FAINT)
    center(d, "《执辔》· 系统驾驭", 990, f_block, WHITE)
    center(d, "善御马者，正衔勒，齐辔策。", 1080, f_quote, GRAY)

    arrow(d, W // 2, 1150, 1240)

    # ---- 块三（橙色高亮框）：总思想 + 四命题 ----
    box_top, box_bottom = 1280, 1830
    box_margin = 130
    rounded(d, [box_margin, box_top, W - box_margin, box_bottom], 18,
            fill=CARD, outline=ORANGE, width=3)
    f_box_title = ImageFont.truetype(F_CN_HEAVY, 60)
    center(d, "Agent Harness 总思想", box_top + 52, f_box_title, ORANGE)
    center(d, "从模型能力到工程能力", box_top + 140, f_box_title, WHITE)
    d.line([(box_margin + 60, box_top + 250), (W - box_margin - 60, box_top + 250)],
           fill=BORDER, width=1)

    # 四命题 2×2
    f_num = ImageFont.truetype(F_MONO, 34)
    f_name = ImageFont.truetype(F_CN_HEAVY, 46)
    props = [("01", "能力转化"), ("02", "系统驾驭"),
             ("03", "系统协作"), ("04", "工程构建")]
    row_y = [box_top + 295, box_top + 430]
    col_x = [W // 2 - 250, W // 2 + 250]
    for idx, (num, name) in enumerate(props):
        cx = col_x[idx % 2]
        cy = row_y[idx // 2]
        center(d, num, cy, f_num, ORANGE, x0=cx - 220, x1=cx + 220)
        center(d, name, cy + 50, f_name, WHITE, x0=cx - 220, x1=cx + 220)

    arrow(d, W // 2, box_bottom + 30, box_bottom + 120)

    # ---- 块四：技术实践 ----
    y = box_bottom + 150
    label_cn(d, "— 技术实践 —", y, f_tag, FAINT)
    f_code = ImageFont.truetype(F_CN_HEAVY, 64)
    center(d, "Claude Code", y + 60, f_code, WHITE)
    center(d, "研究 · 拆解 · 实践 · 构建", y + 150, f_quote, GRAY)

    arrow(d, W // 2, y + 220, y + 310)

    # ---- 块五（灰底收束）：自主智能体工程 ----
    y5 = y + 340
    rounded(d, [box_margin, y5, W - box_margin, y5 + 200], 14, fill=CARD)
    f_final = ImageFont.truetype(F_CN_HEAVY, 54)
    center(d, "自主智能体工程", y5 + 40, f_final, WHITE)
    f_final_sub = ImageFont.truetype(F_CN_LIGHT, 34)
    center(d, "从工具使用者，到 Harness 构建者", y5 + 128, f_final_sub, GRAY)

    # ---- 页脚 ----
    f_foot = ImageFont.truetype(F_CN_LIGHT, 26)
    center(d, "《执辔》 · 全书思想结构总览", H - 96, f_foot, FAINT)

    img.save(OUT, "PNG")
    print(f"saved: {OUT}")


if __name__ == "__main__":
    main()
