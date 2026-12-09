#!/usr/bin/env python3
"""《执辔》封面渲染脚本。

设计哲学见 scripts/design/cover-philosophy.md：
黑（工程与沉默）× 白（图纸的理性）× 橙（唯一的炽热）。
八条缰绳（Harness 八大系统）从画面上方收敛于一点，再由一线向下引出——
散落的能力收敛为可驾驭的行动。

用法：python scripts/design_cover.py   输出 cover.png（1600×2400，2:3 书封）
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H = 1600, 2400

INK = "#0A0A0B"        # 底色：淬火的黑
GRID = "#141518"       # 图纸网格
GRID_MAJOR = "#1B1D21"
WHITE = "#E8E6E1"      # 纸白
WHITE_DIM = "#8A8F98"  # 灰注
ORANGE = "#FF7A1A"     # 唯一的炽热

FONT_DIR = Path(r"c:\Users\笑太一\.trae-cn\skills\canvas-design\canvas-fonts")
F_CN_HEAVY = r"C:\Windows\Fonts\msyhbd.ttc"    # 黑体：碑刻般的书名
F_CN_LIGHT = r"C:\Windows\Fonts\Deng.ttf"      # 等线：刻度般的引文
F_MONO = FONT_DIR / "DMMono-Regular.ttf"       # 仪器标注
F_DISPLAY = FONT_DIR / "BigShoulders-Bold.ttf" # 大写标签


def bezier(p0, p1, p2, p3, n=120):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t ** 2 * p2[0] + t ** 3 * p3[0]
        y = (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t ** 2 * p2[1] + t ** 3 * p3[1]
        pts.append((x, y))
    return pts


def draw_curve(draw, pts, color, width):
    draw.line(pts, fill=color, width=width, joint="curve")


def draw_vertical_text(draw, text, x, y, font, color, gap=8):
    """竖排文字（自上而下）。"""
    for ch in text:
        bbox = draw.textbbox((x, y), ch, font=font)
        ch_h = bbox[3] - bbox[1]
        draw.text((x, y), ch, font=font, fill=color)
        y += ch_h + gap
    return y


def main():
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)

    # ---- 图纸网格（模数 80，主格 400）----
    for x in range(0, W + 1, 80):
        d.line([(x, 0), (x, H)], fill=GRID_MAJOR if x % 400 == 0 else GRID, width=1)
    for y in range(0, H + 1, 80):
        d.line([(0, y), (W, y)], fill=GRID_MAJOR if y % 400 == 0 else GRID, width=1)

    # ---- 底纹：巨大的"辔"字水印，几乎沉入黑底 ----
    f_wm = ImageFont.truetype(F_CN_HEAVY, 1500)
    d.text((W - 1520, H - 1750), "辔", font=f_wm, fill="#0D0E10")

    # ---- 缰绳：八条曲线收敛于一点 ----
    NODE = (860, 1330)  # 汇聚点：御者之手
    sources = [150, 260, 370, 480, 590, 700, 810, 920]  # 八大系统的起点（画面上缘）
    labels = ["CONTEXT", "CAPABILITY", "TOOL", "EVENT", "MEMORY", "SECURITY", "EXECUTION", "RELIABILITY"]
    f_idx = ImageFont.truetype(str(F_MONO), 24)

    for i, (sx, label) in enumerate(zip(sources, labels)):
        # 控制点让弧线先向右展开再收束，形成"驾车"的韵律
        pts = bezier((sx, -20), (sx + 340, 420), (NODE[0] - 180, 760), NODE)
        draw_curve(d, pts, "#3A3E46", 3)
        # 起点节点 + 图版式编号（编号对应左上角图例，避免标注重叠）
        d.ellipse([sx - 5, -5, sx + 5, 5], fill=WHITE_DIM)
        d.text((sx - 14, 26), f"{i + 1:02d}", font=f_idx, fill=WHITE_DIM)

    # 汇聚点：橙色实心方块（Harness 之意：力量的组织者）
    node_size = 26
    d.rectangle([NODE[0] - node_size, NODE[1] - node_size, NODE[0] + node_size, NODE[1] + node_size], fill=ORANGE)
    d.text((NODE[0] + 48, NODE[1] - 16), "HARNESS", font=ImageFont.truetype(str(F_DISPLAY), 40), fill=WHITE)

    # 由汇聚点向下引出的单线（执行），末端标注
    d.line([(NODE[0], NODE[1] + node_size), (NODE[0], 1740)], fill=ORANGE, width=5)
    d.text((NODE[0] + 48, 1700), "EXECUTE", font=ImageFont.truetype(str(F_DISPLAY), 40), fill=ORANGE)
    d.polygon([(NODE[0] - 12, 1728), (NODE[0] + 12, 1728), (NODE[0], 1750)], fill=ORANGE)

    # 刻度点：缰绳上的"约束记号"（权限/检查点），分布在中段弧线上
    for t, sx in zip((0.35, 0.55, 0.75), (260, 480, 700)):
        pts = bezier((sx, -20), (sx + 340, 420), (NODE[0] - 180, 760), NODE)
        px, py = pts[int(len(pts) * t)]
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=WHITE)

    # ---- 书名：竖排"执辔"，右侧垂直轴线 ----
    f_title = ImageFont.truetype(F_CN_HEAVY, 300)
    tx = 1220
    y_end = draw_vertical_text(d, "执辔", tx, 280, f_title, WHITE, gap=40)

    # ---- 朱印：橙色方印"御" ----
    seal_x, seal_y, seal_s = tx + 8, y_end + 56, 144
    d.rectangle([seal_x, seal_y, seal_x + seal_s, seal_y + seal_s], fill=ORANGE)
    f_seal = ImageFont.truetype(F_CN_HEAVY, 96)
    bbox = d.textbbox((0, 0), "御", font=f_seal)
    d.text((seal_x + (seal_s - (bbox[2] - bbox[0])) / 2 - bbox[0],
            seal_y + (seal_s - (bbox[3] - bbox[1])) / 2 - bbox[1]), "御", font=f_seal, fill=INK)

    # ---- 图例：八系统编号对照（图版语言，两行排布）----
    f_legend = ImageFont.truetype(str(F_MONO), 24)
    legend_items = [f"{i + 1:02d} {label}" for i, label in enumerate(labels)]
    lx, ly = 96, 160
    d.text((lx, ly), "  ·  ".join(legend_items[:4]), font=f_legend, fill=WHITE_DIM)
    d.text((lx, ly + 40), "  ·  ".join(legend_items[4:]), font=f_legend, fill=WHITE_DIM)

    # ---- 引文：左缘竖排（刻度般冷静）----
    f_quote = ImageFont.truetype(F_CN_LIGHT, 44)
    draw_vertical_text(d, "一器而工聚焉者", 96, 420, f_quote, "#6E747E", gap=18)
    draw_vertical_text(d, "车为多", 96, 1200, f_quote, "#6E747E", gap=18)
    f_attr = ImageFont.truetype(F_CN_LIGHT, 30)
    draw_vertical_text(d, "周礼·考工记", 178, 560, f_attr, "#4A4F58", gap=12)

    # ---- 顶部图版标注（工程制图语言）----
    f_plate = ImageFont.truetype(str(F_MONO), 26)
    d.text((96, 96), "PLATE No.001", font=f_plate, fill=WHITE_DIM)
    plate_w = d.textlength("PLATE No.001", font=f_plate)
    d.line([(96 + plate_w + 20, 110), (560, 110)], fill="#2A2D33", width=1)
    d.text((W - 96 - d.textlength("AGENT HARNESS", font=f_plate), 96), "AGENT HARNESS", font=f_plate, fill=WHITE_DIM)

    # ---- 底部信息栏 ----
    f_sub_cn = ImageFont.truetype(F_CN_HEAVY, 58)
    d.text((96, 2050), "Agent Harness 与智能体工程", font=f_sub_cn, fill=WHITE)
    f_sub_en = ImageFont.truetype(str(F_MONO), 30)
    en = "FROM CLAUDE CODE TO AUTONOMOUS AGENTS"
    d.text((96, 2150), " ".join(en), font=f_sub_en, fill=ORANGE)
    rule_y = 2230
    d.line([(96, rule_y), (W - 96, rule_y)], fill="#2A2D33", width=1)
    d.text((96, rule_y + 18), "ZHIFEI · 2026", font=f_sub_en, fill=WHITE_DIM)
    d.text((W - 96 - d.textlength("SIX PARTS · 28 CHAPTERS", font=f_sub_en), rule_y + 18),
           "SIX PARTS · 28 CHAPTERS", font=f_sub_en, fill=WHITE_DIM)

    out = ROOT / "cover.png"
    img.save(out, "PNG")
    print(f"saved: {out}")


if __name__ == "__main__":
    main()
