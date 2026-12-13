# -*- coding: utf-8 -*-
"""图 12-1 Skill 的内部结构：SKILL.md 入口与三个附属目录的服务关系（出版版纸白）"""
from PIL import Image, ImageDraw, ImageFont

W = 1560
BG = "#FFFFFF"          # 图底纯白，与页面 #FAFAF8 区分
INK = "#1A1A1A"
GRAY = "#6E747E"
ORANGE = "#FF7A1A"
ORANGE_DEEP = "#B45309"
CARD = "#FFFFFF"
BORDER = "#DDD9D0"

FB = r"C:\Windows\Fonts\msyhbd.ttc"   # 中文粗
FL = r"C:\Windows\Fonts\Deng.ttf"     # 中文轻
FM = r"C:\Windows\Fonts\consola.ttf"  # 纯 ASCII 文件名

f_card_title = ImageFont.truetype(FB, 40)   # 卡片主标题（SKILL.md / scripts/）
f_card_role  = ImageFont.truetype(FB, 26)   # 角色标签（橙）
f_file       = ImageFont.truetype(FM, 26)   # 文件名（ASCII）
f_sub        = ImageFont.truetype(FL, 26)   # 副文
f_arrow_tag  = ImageFont.truetype(FL, 24)   # 箭头标注
f_foot       = ImageFont.truetype(FL, 28)   # 底部收束句

img = Image.new("RGB", (W, 1000), BG)
d = ImageDraw.Draw(img)

def center(d, text, y, font, color, x0=0, x1=W):
    w = d.textlength(text, font=font)
    d.text(((x0 + x1) / 2 - w / 2, y), text, font=font, fill=color)

# ---- 顶部卡片：SKILL.md（必需入口，橙色边框强调）----
TX0, TY0, TX1, TY1 = 380, 60, 1180, 240
d.rounded_rectangle([TX0, TY0, TX1, TY1], radius=14, fill=CARD, outline=ORANGE, width=3)
center(d, "SKILL.md", TY0 + 52, f_card_title, INK, TX0, TX1)
center(d, "核心入口 · 必需文件", TY0 + 122, f_card_role, ORANGE_DEEP, TX0, TX1)

# ---- 三个附属目录卡片 ----
CW, CH, GAP = 440, 200, 50
CX = [70, 70 + CW + GAP, 70 + (CW + GAP) * 2]
CY = 400
cards = [
    ("scripts/",    "程序资源", "watch_build_log.ps1"),
    ("references/", "参考资料", "error-playbook.md"),
    ("assets/",     "配套资源", "notify-template.md"),
]
centers = []
for x, (title, role, fname) in zip(CX, cards):
    d.rounded_rectangle([x, CY, x + CW, CY + CH], radius=14, fill=CARD, outline=BORDER, width=2)
    center(d, title, CY + 34, f_card_title, INK, x, x + CW)
    center(d, role, CY + 100, f_card_role, ORANGE_DEEP, x, x + CW)
    center(d, fname, CY + 148, f_file, GRAY, x, x + CW)
    centers.append(x + CW / 2)

# ---- 箭头：SKILL.md → 三目录（服务与被服务）----
tags = ["调用执行", "按需查阅", "按模板填充"]
sx, sy = W / 2, TY1  # 起点：SKILL.md 底边中点
for cx, tag in zip(centers, tags):
    ex, ey = cx, CY
    mx, my = (sx + ex) / 2, (sy + ey) / 2
    d.line([(sx, sy + 6), (ex, ey - 16)], fill=ORANGE, width=3)
    # 箭头三角（沿终点方向）
    d.polygon([(ex - 10, ey - 20), (ex + 10, ey - 20), (ex, ey)], fill=ORANGE)
    d.ellipse([sx - 4, sy + 2, sx + 4, sy + 10], fill=ORANGE)
    tw = d.textlength(tag, font=f_arrow_tag)
    d.text((mx - tw / 2, my - 30), tag, font=f_arrow_tag, fill=ORANGE_DEEP)

# ---- 底部收束句 ----
center(d, "SKILL.md 是唯一的必需入口，三个附属目录按需配备，由它按任务调用", CY + CH + 64, f_foot, GRAY)

# ---- 画布校验：内容底边必须留出下边距 ----
bottom = CY + CH + 64 + 40
assert bottom + 30 < img.height, f"内容底边 {bottom} 超出画布 {img.height}"
img = img.crop((0, 0, W, bottom + 30))
img.save(r"d:\AI\BOOK\agent-harness-book\docs\images\skill_structure.png")
print("saved", img.size)
