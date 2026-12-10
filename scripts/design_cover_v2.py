#!/usr/bin/env python3
"""《执辔》封面 v2 —— 橙白黑三色块版式（PH 色系：橙打底、黑白字体）。

版式结构：
  1. 橙色块头部：工程标签 + 大字书名（黑）+ 两行副标题（白）
  2. 白底插画区：驷马战车线刻版画（scripts/design/chariot_illustration.jpg）
  3. 白底信息区：《考工记》引文 + 金句 + 作者

用法：python scripts/design_cover_v2.py   输出 cover-v2.png（1600×2400，2:3 书封）
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H = 1600, 2400
ML = 120  # 左右统一页边距

# ---- 配色：橙白黑（PH 色系：黑底 + 橙 #FF9000 强调 + 白字） ----
PAPER = "#FFFFFF"
BLACK = "#0A0A0B"
INK = "#1A1A1A"
GRAY = "#6E747E"
ACCENT = "#FF9000"

F_CN_HEAVY = r"C:\Windows\Fonts\msyhbd.ttc"  # 中文粗体（可排中英混排）
F_CN_LIGHT = r"C:\Windows\Fonts\Deng.ttf"    # 等线（引文注）
F_MONO = Path(r"c:\Users\笑太一\.trae-cn\skills\canvas-design\canvas-fonts"
              r"\DMMono-Regular.ttf")        # 纯 ASCII 标签专用


def tracked(d, xy, text, font, fill, tracking=6):
    """带字距的英文标签（逐字符绘制）。"""
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + tracking
    return x


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ================= 1. 品红色块头部 =================
    f_label = ImageFont.truetype(str(F_MONO), 42)
    f_title = ImageFont.truetype(F_CN_HEAVY, 380)
    f_sub1 = ImageFont.truetype(F_CN_HEAVY, 76)
    f_sub2 = ImageFont.truetype(F_CN_HEAVY, 48)

    # 先按光标式布局预算色块高度，画块后再画字（避免被矩形覆盖）
    y = 220 + 470 + 120 + 90  # 书名与两行副标题的累计底边
    block_h = y + 90

    d.rectangle([0, 0, W, block_h], fill=ACCENT)

    y = 130
    tracked(d, (ML, y), "AGENT HARNESS ENGINEERING", f_label, BLACK, tracking=10)
    y = 220
    d.text((ML, y), "执辔", font=f_title, fill=BLACK)
    y += 470
    d.text((ML, y), "Agent Harness 与智能体工程", font=f_sub1, fill=PAPER)
    y += 120
    d.text((ML, y), "—— 从 Claude Code 到自主智能体", font=f_sub2, fill=PAPER)

    # ================= 2. 白底插画区 =================
    art = Image.open(ROOT / "scripts" / "design" / "chariot_illustration.jpg").convert("RGB")
    # 白点归一化：235 以上全部推到纯白（消除 JPG 渐晕灰底），以下线性拉伸
    aw, ah = art.size
    art = art.point([255 if v >= 235 else min(255, int(v * 255 / 235))
                     for _ in range(3) for v in range(256)])
    box_w, zone_top, zone_bottom = W - 2 * ML, block_h + 50, 1920
    scale = min(box_w / art.width, (zone_bottom - zone_top) / art.height)
    art = art.resize((int(art.width * scale), int(art.height * scale)), Image.LANCZOS)
    art_x = (W - art.width) // 2
    art_y = zone_top + (zone_bottom - zone_top - art.height) // 2
    img.paste(art, (art_x, art_y))
    art_bottom = art_y + art.height

    # ================= 3. 白底信息区 =================
    f_quote = ImageFont.truetype(F_CN_HEAVY, 60)
    f_attr = ImageFont.truetype(F_CN_LIGHT, 38)
    f_tag = ImageFont.truetype(F_CN_HEAVY, 48)
    f_author = ImageFont.truetype(F_CN_LIGHT, 40)

    ly = max(art_bottom + 60, 1900)
    d.line([(ML, ly), (W - ML, ly)], fill=ACCENT, width=3)
    ly += 50
    d.text((ML, ly), "一器而工聚焉者，车为多。", font=f_quote, fill=INK)
    ly += 90
    d.text((ML, ly), "——《周礼·冬官考工记》", font=f_attr, fill=GRAY)
    ly += 70
    d.text((ML, ly), "古人造车，百工协作；今人造 Agent，万物能合。", font=f_tag, fill=INK)
    ly += 85
    d.text((ML, ly), "作者　元进式", font=f_author, fill=GRAY)
    ly += 55

    assert ly + 60 < H, f"底部溢出：内容底边 {ly} 超出画布 {H}"
    out = ROOT / "cover-v2.png"
    img.save(out, "PNG")
    print(f"accent: {ACCENT}, block_h={block_h}, art_bottom={art_bottom}, bottom={ly}")
    print(f"saved: {out}")


if __name__ == "__main__":
    main()
