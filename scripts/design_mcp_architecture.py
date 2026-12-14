# -*- coding: utf-8 -*-
"""图 13-1 MCP 的架构：Host、Client 与 Server（出版版纸白，book-plate-design 体系）

布局：Host 大框（橙边）内含三个 Client 卡片 → 三条 1:1 箭头穿过传输标注芯片 →
三个 Server 卡片；连接列之间虚线隔断，表现「Server 之间互不可见」。
"""
from PIL import Image, ImageDraw, ImageFont

W = 1560
BG = "#FFFFFF"          # 图底纯白，与页面 #FAFAF8 区分
INK = "#1A1A1A"
GRAY = "#6E747E"
FAINT = "#9AA0A8"
ORANGE = "#FF7A1A"
ORANGE_DEEP = "#B45309"
CARD = "#FFFFFF"
BORDER = "#DDD9D0"

FB = r"C:\Windows\Fonts\msyhbd.ttc"   # 中文粗
FL = r"C:\Windows\Fonts\Deng.ttf"     # 中文轻
FM = r"C:\Windows\Fonts\consola.ttf"  # 纯 ASCII 文本

f_title   = ImageFont.truetype(FB, 40)   # Host 主标题
f_sub     = ImageFont.truetype(FL, 26)   # Host 副文
f_card    = ImageFont.truetype(FB, 36)   # 卡片主标题（Client 1 / Server 1）
f_role    = ImageFont.truetype(FB, 24)   # 角色标签（橙）
f_ascii   = ImageFont.truetype(FM, 24)   # ASCII 示例
f_chip    = ImageFont.truetype(FM, 26)   # 传输芯片（纯 ASCII）
f_note    = ImageFont.truetype(FL, 26)   # 脚注
f_foot    = ImageFont.truetype(FL, 28)   # 底部收束句

img = Image.new("RGB", (W, 1000), BG)
d = ImageDraw.Draw(img)

def center(d, text, y, font, color, x0=0, x1=W):
    w = d.textlength(text, font=font)
    d.text(((x0 + x1) / 2 - w / 2, y), text, font=font, fill=color)

def dashed_v(d, x, y0, y1, color=FAINT, dash=10, gap=8, width=2):
    y = y0
    while y < y1:
        y_end = min(y + dash, y1)
        d.line([(x, y), (x, y_end)], fill=color, width=width)
        y = y_end + gap

# ---- Host 大框（橙边强调）----
HX0, HY0, HX1 = 70, 60, 1490
center(d, "Host　AI 应用", HY0 + 34, f_title, INK)
center(d, "Claude Code · Claude 桌面版 · IDE 插件……", HY0 + 100, f_sub, GRAY)

# ---- Client 卡片（Host 内部，一对一连接器）----
CW, CH, GAP, CPAD = 380, 130, 60, 80
CX = [HX0 + CPAD, HX0 + CPAD + CW + GAP, HX0 + CPAD + (CW + GAP) * 2]
CY = 210
client_centers = []
for x in CX:
    d.rounded_rectangle([x, CY, x + CW, CY + CH], radius=14, fill=CARD, outline=BORDER, width=2)
    center(d, "Client", CY + 24, f_card, INK, x, x + CW)
    center(d, "连接器 · 一对一", CY + 82, f_role, ORANGE_DEEP, x, x + CW)
    client_centers.append(x + CW / 2)
HY1 = CY + CH + 50
d.rounded_rectangle([HX0, HY0, HX1, HY1], radius=18, outline=ORANGE, width=4)

# ---- 连接列之间的虚线隔断（Server 之间互不可见）----
sep_xs = [((client_centers[0] + client_centers[1]) / 2),
          ((client_centers[1] + client_centers[2]) / 2)]
SEP_Y0, SEP_Y1 = HY1 + 16, HY1 + 136
for sx in sep_xs:
    dashed_v(d, sx, SEP_Y0, SEP_Y1)

# ---- 三条 1:1 箭头：Client → Server ----
SY = HY1 + 160
for cx in client_centers:
    d.line([(cx, HY1 + 4), (cx, SY - 16)], fill=ORANGE, width=3)
    d.polygon([(cx - 10, SY - 20), (cx + 10, SY - 20), (cx, SY)], fill=ORANGE)
    d.ellipse([cx - 4, HY1 + 2, cx + 4, HY1 + 10], fill=ORANGE)

# ---- 传输芯片（盖在中间箭头上，白底描边）----
chip_text = "JSON-RPC 2.0  |  1:1  |  STDIO / Streamable HTTP"
tw = d.textlength(chip_text, font=f_chip)
chip_w, chip_h = tw + 56, 48
chip_x, chip_y = W / 2 - chip_w / 2, (HY1 + SY) / 2 - chip_h / 2
d.rounded_rectangle([chip_x, chip_y, chip_x + chip_w, chip_y + chip_h],
                    radius=10, fill=CARD, outline=BORDER, width=2)
d.text((chip_x + 28, chip_y + 9), chip_text, font=f_chip, fill=INK)

# ---- Server 卡片 ----
SW, SH = 380, 190
servers = [
    ("Server 1", "数据库", "database"),
    ("Server 2", "代码仓库", "github"),
    ("Server 3", "串口设备", "serial"),
]
for cx, (title, role, fname) in zip(client_centers, servers):
    x = cx - SW / 2
    d.rounded_rectangle([x, SY, x + SW, SY + SH], radius=14, fill=CARD, outline=ORANGE, width=3)
    center(d, title, SY + 30, f_card, INK, x, x + SW)
    center(d, role, SY + 92, f_role, ORANGE_DEEP, x, x + SW)
    center(d, fname, SY + 140, f_ascii, GRAY, x, x + SW)

# ---- 脚注与收束句 ----
note_y = SY + SH + 44
center(d, "每条连接有独立的会话与能力协商，Server 之间互不可见", note_y, f_note, GRAY)
foot_y = note_y + 52
center(d, "N 个应用 + M 个 Server：各实现一次，所有组合自动成立", foot_y, f_foot, ORANGE_DEEP)

# ---- 画布校验：内容底边必须留出下边距 ----
bottom = foot_y + 40
assert bottom + 30 < img.height, f"内容底边 {bottom} 超出画布 {img.height}"
img = img.crop((0, 0, W, bottom + 30))
img.save(r"d:\AI\BOOK\agent-harness-book\docs\images\mcp_architecture.png")
print("saved", img.size)
