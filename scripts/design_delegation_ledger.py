# -*- coding: utf-8 -*-
"""图 19-2 委派与回收：两份上下文的账本（出版版纸白，book-plate-design 体系）

左：编排者上下文（只装结论与综合）；右：执行者上下文（过程、检索、中间产物）。
上：委派（三要素）；下：回收（仅结论摘要）。核心：主循环支付结论的成本，不支付过程的成本。
"""
from PIL import Image, ImageDraw, ImageFont

W = 1560
BG = "#FFFFFF"
INK = "#1A1A1A"
GRAY = "#6E747E"
ORANGE = "#FF7A1A"
ORANGE_DEEP = "#B45309"
CARD = "#FFFFFF"
BORDER = "#DDD9D0"

FB = r"C:\Windows\Fonts\msyhbd.ttc"   # 中文粗
FL = r"C:\Windows\Fonts\Deng.ttf"     # 中文轻

f_box  = ImageFont.truetype(FB, 36)   # 上下文框标题
f_sub  = ImageFont.truetype(FL, 24)   # 框内副文
f_tag  = ImageFont.truetype(FL, 26)   # 箭头标注
f_foot = ImageFont.truetype(FL, 26)   # 底部收束句

img = Image.new("RGB", (W, 560), BG)
d = ImageDraw.Draw(img)

def center(d, text, y, font, color, x0=0, x1=W):
    w = d.textlength(text, font=font)
    d.text(((x0 + x1) / 2 - w / 2, y), text, font=font, fill=color)

# ---- 左右两份上下文 ----
LX0, LX1, RX0, RX1, BY0, BY1 = 120, 560, 1000, 1440, 130, 430
d.rounded_rectangle([LX0, BY0, LX1, BY1], radius=16, fill=CARD,
                    outline=ORANGE, width=4)
center(d, "编排者上下文", BY0 + 42, f_box, INK, LX0, LX1)
center(d, "主循环 · 分解与综合", BY0 + 110, f_sub, GRAY, LX0, LX1)
center(d, "只装结论", BY0 + 150, f_sub, ORANGE_DEEP, LX0, LX1)

d.rounded_rectangle([RX0, BY0, RX1, BY1], radius=16, fill=CARD,
                    outline=BORDER, width=3)
center(d, "执行者上下文", BY0 + 42, f_box, INK, RX0, RX1)
center(d, "独立窗口 · 互不可见", BY0 + 110, f_sub, GRAY, RX0, RX1)
center(d, "过程 · 检索 · 中间产物", BY0 + 150, f_sub, GRAY, RX0, RX1)

# ---- 上行箭头：委派（三要素）----
d.line([(LX1 + 8, 200), (RX0 - 20, 200)], fill=ORANGE, width=3)
d.polygon([(RX0 - 4, 188), (RX0 - 4, 212), (RX0 - 22, 200)], fill=ORANGE)
d.ellipse([LX1 + 4, 196, LX1 + 12, 204], fill=ORANGE)
center(d, "委派三要素：目标 · 格式 · 指引", 150, f_tag, ORANGE_DEEP, LX1, RX0)

# ---- 下行箭头：回收（仅结论）----
d.line([(RX0 - 8, 360), (LX1 + 20, 360)], fill=GRAY, width=3)
d.polygon([(LX1 + 4, 348), (LX1 + 4, 372), (LX1 + 22, 360)], fill=GRAY)
d.ellipse([RX0 - 12, 356, RX0 - 4, 364], fill=GRAY)
center(d, "回收：仅结论摘要", 384, f_tag, GRAY, LX1, RX0)

# ---- 底部收束句 ----
center(d, "过程留在执行者上下文，随其生命周期消散——主循环支付结论的成本，不支付过程的成本",
       462, f_foot, GRAY)

bottom = 462 + 40
assert bottom + 30 < img.height, f"内容底边 {bottom} 超出画布 {img.height}"
img = img.crop((0, 0, W, bottom + 30))
img.save(r"d:\AI\BOOK\agent-harness-book\docs\images\delegation_ledger.png")
print("saved", img.size)
