# -*- coding: utf-8 -*-
"""图 19-1 三种编排模式（Supervisor / Planner-Executor / Peer-to-Peer）三联板（出版版纸白）

book-plate-design 体系：橙只用于强调（编排角色框/箭头/认领），正文黑灰白。
每个面板回答同一组问题：谁做决策、任务怎么分、结果怎么收。
"""
import math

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

f_mode   = ImageFont.truetype(FB, 32)   # 模式名（ASCII）
f_sub    = ImageFont.truetype(FL, 24)   # 中文副题
f_role   = ImageFont.truetype(FB, 22)   # 角色卡标题
f_role_s = ImageFont.truetype(FL, 20)   # 角色卡副文
f_plan   = ImageFont.truetype(FL, 22)   # 计划条文本
f_tag    = ImageFont.truetype(FL, 22)   # 行为标注
f_note   = ImageFont.truetype(FL, 22)   # 面板脚注
f_foot   = ImageFont.truetype(FL, 28)   # 底部收束句

img = Image.new("RGB", (W, 700), BG)
d = ImageDraw.Draw(img)

def center(d, text, y, font, color, x0, x1):
    w = d.textlength(text, font=font)
    d.text(((x0 + x1) / 2 - w / 2, y), text, font=font, fill=color)

def dashed_line(d, x0, y0, x1, y1, color=ORANGE, dash=9, gap=6, width=2):
    length = math.hypot(x1 - x0, y1 - y0)
    if length == 0:
        return
    dx, dy = (x1 - x0) / length, (y1 - y0) / length
    t = 0.0
    while t < length:
        t_end = min(t + dash, length)
        d.line([(x0 + dx * t, y0 + dy * t), (x0 + dx * t_end, y0 + dy * t_end)],
               fill=color, width=width)
        t = t_end + gap

def arrow_head_down(d, x, y, color=ORANGE):
    d.polygon([(x - 9, y - 16), (x + 9, y - 16), (x, y)], fill=color)

def card(d, x0, y0, x1, y1, title, sub=None, outline=BORDER, width=2):
    d.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=CARD,
                        outline=outline, width=width)
    if sub is None:
        center(d, title, (y0 + y1) / 2 - 14, f_role, INK, x0, x1)
    else:
        center(d, title, y0 + 12, f_role, INK, x0, x1)
        center(d, sub, y0 + 44, f_role_s, ORANGE_DEEP, x0, x1)

def mini_cards(px0, cw=130, gap=12):
    xs = [px0 + 26, px0 + 26 + cw + gap, px0 + 26 + (cw + gap) * 2]
    return xs, [x + cw / 2 for x in xs]

# ---- 面板外框与标题 ----
PW = 466
PX = [40, 546, 1052]
modes = [
    ("Supervisor", "编排者 — 工作者"),
    ("Planner-Executor", "计划者 — 执行者"),
    ("Peer-to-Peer", "平级协作"),
]
for x, (name, sub) in zip(PX, modes):
    d.rounded_rectangle([x - 14, 34, x + PW + 14, 506], radius=16,
                        outline=BORDER, width=2)
    center(d, name, 52, f_mode, INK, x, x + PW)
    center(d, sub, 96, f_sub, GRAY, x, x + PW)

# ---- 面板一：Supervisor ----
px0, cx = PX[0], PX[0] + PW / 2
card(d, cx - 120, 140, cx + 120, 225, "编排者", sub="分解 · 委派 · 汇总",
     outline=ORANGE, width=3)
xs, centers = mini_cards(px0)
for wx, label in zip(xs, ("工作者 1", "工作者 2", "工作者 3")):
    card(d, wx, 330, wx + 130, 400, label)
for c in centers:
    d.line([(cx, 229), (c, 314)], fill=ORANGE, width=3)
    arrow_head_down(d, c, 330)
center(d, "委派", 256, f_tag, ORANGE_DEEP, px0 + 6, px0 + 90)
center(d, "结论交回编排者，工作者互不通信", 420, f_note, GRAY, px0, px0 + PW)

# ---- 面板二：Planner-Executor ----
px0, cx = PX[1], PX[1] + PW / 2
card(d, cx - 120, 140, cx + 120, 225, "计划者", sub="先出完整计划",
     outline=ORANGE, width=3)
xs, centers = mini_cards(px0)
d.rounded_rectangle([cx - 195, 255, cx + 195, 320], radius=10, fill=CARD,
                    outline=BORDER, width=2)
center(d, "① 分解 → ② 排序 → ③ 定交付", 276, f_plan, INK, cx - 195, cx + 195)
d.line([(cx, 324), (cx, 364)], fill=ORANGE, width=3)
arrow_head_down(d, cx, 380)
for wx, label in zip(xs, ("执行者 1", "执行者 2", "执行者 3")):
    card(d, wx, 380, wx + 130, 450, label)
center(d, "计划前置，执行照单推进", 470, f_note, GRAY, px0, px0 + PW)

# ---- 面板三：Peer-to-Peer ----
px0, cx = PX[2], PX[2] + PW / 2
card(d, cx - 170, 140, cx + 170, 235, "共享任务列表", sub="状态 · 负责人 · 产出",
     outline=ORANGE, width=3)
xs, centers = mini_cards(px0)
for wx, label in zip(xs, ("队友 A", "队友 B", "队友 C")):
    card(d, wx, 330, wx + 130, 400, label)
for c in centers:
    dashed_line(d, cx, 239, c, 312)
    arrow_head_down(d, c, 330)
center(d, "认领", 256, f_tag, ORANGE_DEEP, px0 + 6, px0 + 90)
dashed_line(d, centers[0] + 62, 365, centers[1] - 62, 365,
            color=GRAY, dash=6, gap=5)
dashed_line(d, centers[1] + 62, 365, centers[2] - 62, 365,
            color=GRAY, dash=6, gap=5)
center(d, "队友直连互发消息，不事事经过中转", 420, f_note, GRAY, px0, px0 + PW)

# ---- 底部收束句 ----
center(d, "三种模式回答同一组问题：谁做决策 · 任务怎么分 · 结果怎么收",
       548, f_foot, GRAY, 0, W)

bottom = 548 + 40
assert bottom + 30 < img.height, f"内容底边 {bottom} 超出画布 {img.height}"
img = img.crop((0, 0, W, bottom + 30))
img.save(r"d:\AI\BOOK\agent-harness-book\docs\images\multiagent_modes.png")
print("saved", img.size)
