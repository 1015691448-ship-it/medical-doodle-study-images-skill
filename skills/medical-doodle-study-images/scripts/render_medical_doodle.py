#!/usr/bin/env python3
"""Render a Chinese medical doodle study card or poster from JSON."""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError as exc:
    raise SystemExit("Pillow is required. Install pillow or use the Codex bundled Python runtime.") from exc


W, H = 1080, 1920
BG = "#fbfcff"
PAPER = "#fffdf8"
INK = "#1f2937"
MUTED = "#64748b"
BLUE = "#2563eb"
TEAL = "#0f766e"
RED = "#dc2626"
ORANGE = "#f97316"
GREEN = "#16a34a"
PURPLE = "#7c3aed"
LINE = "#cbd5e1"
PALE_BLUE = "#e0f2fe"
PALE_RED = "#fee2e2"
PALE_GREEN = "#dcfce7"
PALE_PURPLE = "#ede9fe"


FONT_CANDIDATES = [
    "/System/Library/Fonts/PingFang.ttc",
    "/System/Library/Fonts/STHeiti Light.ttc",
    "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
    "/Library/Fonts/Arial Unicode.ttf",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
]


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size=size, index=0)
            except Exception:
                continue
    return ImageFont.load_default()


F_TITLE = font(58, True)
F_SUB = font(28)
F_H = font(36, True)
F_BODY = font(28)
F_SMALL = font(24)
F_LABEL = font(25, True)
F_POSTER = font(56, True)
F_CARD = font(25, True)
F_TINY = font(21)


def text_size(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.ImageFont) -> tuple[int, int]:
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def wrap_text(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.ImageFont, max_w: int) -> list[str]:
    if not text:
        return []
    lines: list[str] = []
    cur = ""
    for ch in str(text):
        trial = cur + ch
        if text_size(draw, trial, fnt)[0] <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw: ImageDraw.ImageDraw, xy: tuple[int, int], text: str, fnt, fill=INK, max_w=400, line_gap=8):
    x, y = xy
    for line in wrap_text(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += text_size(draw, line, fnt)[1] + line_gap
    return y


def round_rect(draw, box, radius=24, fill="#ffffff", outline=LINE, width=2):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def color_pair(name: str) -> tuple[str, str]:
    pairs = {
        "red": (PALE_RED, RED),
        "blue": (PALE_BLUE, BLUE),
        "green": (PALE_GREEN, GREEN),
        "orange": ("#ffedd5", ORANGE),
        "purple": (PALE_PURPLE, PURPLE),
    }
    return pairs.get(str(name).lower(), ("#ffffff", LINE))


def arrow(draw, start, end, fill=INK, width=5):
    draw.line([start, end], fill=fill, width=width)
    x1, y1 = start
    x2, y2 = end
    ang = math.atan2(y2 - y1, x2 - x1)
    size = 16
    pts = [
        (x2, y2),
        (x2 - size * math.cos(ang - math.pi / 6), y2 - size * math.sin(ang - math.pi / 6)),
        (x2 - size * math.cos(ang + math.pi / 6), y2 - size * math.sin(ang + math.pi / 6)),
    ]
    draw.polygon(pts, fill=fill)


def organ_shape(draw, kind: str, cx: int, cy: int, scale: float = 1.0):
    s = scale
    if kind == "heart":
        draw.ellipse((cx - 105*s, cy - 95*s, cx + 5*s, cy + 35*s), fill="#fecaca", outline=RED, width=5)
        draw.ellipse((cx - 5*s, cy - 95*s, cx + 105*s, cy + 35*s), fill="#fecaca", outline=RED, width=5)
        draw.polygon([(cx - 100*s, cy - 15*s), (cx + 100*s, cy - 15*s), (cx, cy + 145*s)], fill="#fecaca", outline=RED)
        draw.line((cx, cy - 65*s, cx, cy + 95*s), fill=RED, width=4)
    elif kind == "lung":
        draw.line((cx, cy - 150*s, cx, cy + 140*s), fill=INK, width=8)
        draw.line((cx, cy - 40*s, cx - 75*s, cy + 10*s), fill=INK, width=7)
        draw.line((cx, cy - 40*s, cx + 75*s, cy + 10*s), fill=INK, width=7)
        draw.ellipse((cx - 220*s, cy - 40*s, cx - 20*s, cy + 240*s), fill=PALE_BLUE, outline=BLUE, width=5)
        draw.ellipse((cx + 20*s, cy - 40*s, cx + 220*s, cy + 240*s), fill=PALE_BLUE, outline=BLUE, width=5)
    elif kind == "brain":
        draw.ellipse((cx - 190*s, cy - 115*s, cx + 190*s, cy + 105*s), fill=PALE_PURPLE, outline=PURPLE, width=5)
        for dx in [-120, -50, 25, 95]:
            draw.arc((cx + dx*s - 60*s, cy - 80*s, cx + dx*s + 80*s, cy + 60*s), 190, 20, fill=PURPLE, width=4)
        draw.line((cx, cy - 105*s, cx, cy + 100*s), fill=PURPLE, width=4)
    elif kind == "kidney":
        draw.ellipse((cx - 170*s, cy - 150*s, cx - 10*s, cy + 150*s), fill=PALE_RED, outline=RED, width=5)
        draw.ellipse((cx + 10*s, cy - 150*s, cx + 170*s, cy + 150*s), fill=PALE_RED, outline=RED, width=5)
        draw.line((cx - 10*s, cy, cx + 10*s, cy), fill=RED, width=5)
        draw.line((cx - 85*s, cy + 125*s, cx - 85*s, cy + 235*s), fill=ORANGE, width=8)
        draw.line((cx + 85*s, cy + 125*s, cx + 85*s, cy + 235*s), fill=ORANGE, width=8)
    elif kind == "liver":
        draw.rounded_rectangle((cx - 230*s, cy - 110*s, cx + 230*s, cy + 100*s), radius=int(70*s), fill="#fed7aa", outline=ORANGE, width=5)
        draw.ellipse((cx + 100*s, cy + 35*s, cx + 155*s, cy + 105*s), fill=PALE_GREEN, outline=GREEN, width=4)
    elif kind == "stomach":
        draw.ellipse((cx - 115*s, cy - 130*s, cx + 150*s, cy + 180*s), fill="#ffedd5", outline=ORANGE, width=5)
        draw.arc((cx - 35*s, cy - 210*s, cx + 155*s, cy - 10*s), 90, 210, fill=ORANGE, width=9)
        draw.arc((cx - 30*s, cy + 90*s, cx + 210*s, cy + 260*s), 170, 300, fill=ORANGE, width=9)
    elif kind == "pancreas":
        pts = [(cx - 250*s, cy + 20*s), (cx - 130*s, cy - 55*s), (cx + 70*s, cy - 40*s), (cx + 250*s, cy + 40*s), (cx + 40*s, cy + 85*s), (cx - 170*s, cy + 70*s)]
        draw.polygon(pts, fill="#fef3c7", outline=ORANGE)
        draw.line((cx - 210*s, cy + 20*s, cx + 210*s, cy + 35*s), fill=ORANGE, width=4)
    elif kind == "uterus":
        draw.ellipse((cx - 95*s, cy - 35*s, cx + 95*s, cy + 160*s), fill=PALE_RED, outline=RED, width=5)
        draw.line((cx - 80*s, cy, cx - 210*s, cy - 50*s), fill=RED, width=8)
        draw.line((cx + 80*s, cy, cx + 210*s, cy - 50*s), fill=RED, width=8)
        draw.ellipse((cx - 245*s, cy - 78*s, cx - 200*s, cy - 33*s), fill="#fff", outline=RED, width=4)
        draw.ellipse((cx + 200*s, cy - 78*s, cx + 245*s, cy - 33*s), fill="#fff", outline=RED, width=4)
        draw.line((cx, cy + 150*s, cx, cy + 255*s), fill=RED, width=8)
    elif kind == "pelvis":
        draw.arc((cx - 180*s, cy - 220*s, cx + 180*s, cy + 205*s), 265, 90, fill=INK, width=5)
        draw.arc((cx - 125*s, cy - 190*s, cx + 110*s, cy + 145*s), 270, 85, fill=INK, width=4)
        draw.ellipse((cx - 105*s, cy - 90*s, cx + 15*s, cy + 35*s), fill=PALE_BLUE, outline=BLUE, width=4)
        draw.line((cx - 45*s, cy + 30*s, cx - 58*s, cy + 165*s), fill=BLUE, width=7)
        draw.ellipse((cx + 10*s, cy - 180*s, cx + 120*s, cy - 55*s), fill=PALE_RED, outline=RED, width=5)
        draw.line((cx + 65*s, cy - 65*s, cx + 50*s, cy + 180*s), fill=RED, width=9)
        draw.arc((cx + 120*s, cy - 45*s, cx + 225*s, cy + 235*s), 90, 270, fill=INK, width=5)
        for yy in range(int(cy - 35*s), int(cy + 165*s), int(24*s)):
            draw.arc((cx + 25*s, yy, cx + 92*s, yy + 24*s), 0, 180, fill=RED, width=2)
    elif kind == "bone":
        draw.line((cx - 150*s, cy, cx + 150*s, cy), fill=INK, width=42)
        for dx in [-185, 185]:
            draw.ellipse((cx + dx*s - 55*s, cy - 58*s, cx + dx*s + 55*s, cy + 58*s), fill="#f8fafc", outline=INK, width=5)
    elif kind == "neuron":
        draw.ellipse((cx - 55*s, cy - 55*s, cx + 55*s, cy + 55*s), fill=PALE_PURPLE, outline=PURPLE, width=5)
        for ang in [0, 60, 120, 190, 250, 310]:
            x = cx + math.cos(math.radians(ang)) * 180*s
            y = cy + math.sin(math.radians(ang)) * 130*s
            draw.line((cx, cy, x, y), fill=PURPLE, width=5)
        draw.line((cx + 55*s, cy, cx + 310*s, cy + 10*s), fill=PURPLE, width=8)
    elif kind == "body":
        draw.ellipse((cx - 55*s, cy - 205*s, cx + 55*s, cy - 95*s), fill="#fef3c7", outline=INK, width=4)
        draw.rounded_rectangle((cx - 95*s, cy - 85*s, cx + 95*s, cy + 165*s), radius=int(55*s), fill=PALE_BLUE, outline=BLUE, width=5)
        draw.line((cx - 95*s, cy - 20*s, cx - 190*s, cy + 80*s), fill=BLUE, width=10)
        draw.line((cx + 95*s, cy - 20*s, cx + 190*s, cy + 80*s), fill=BLUE, width=10)
        draw.line((cx - 45*s, cy + 160*s, cx - 90*s, cy + 330*s), fill=BLUE, width=12)
        draw.line((cx + 45*s, cy + 160*s, cx + 90*s, cy + 330*s), fill=BLUE, width=12)
    else:
        draw.ellipse((cx - 190*s, cy - 120*s, cx + 190*s, cy + 120*s), fill=PALE_BLUE, outline=BLUE, width=5)
        draw.line((cx - 110*s, cy, cx + 110*s, cy), fill=BLUE, width=5)


def draw_callout_labels(draw, labels, box, color=BLUE):
    x0, y0, x1, y1 = box
    left = labels[: (len(labels) + 1) // 2]
    right = labels[(len(labels) + 1) // 2 :]
    cy = (y0 + y1) // 2 + 10
    step_l = max(38, (y1 - y0 - 90) // max(len(left), 1))
    step_r = max(38, (y1 - y0 - 90) // max(len(right), 1))
    for i, text in enumerate(left):
        y = y0 + 64 + i * step_l
        draw_wrapped(draw, (x0 + 8, y - 13), str(text), F_CARD, fill=color, max_w=140, line_gap=2)
        draw.line((x0 + 118, y, (x0 + x1) // 2 - 60, cy - 90 + i * 24), fill=INK, width=2)
    for i, text in enumerate(right):
        y = y0 + 64 + i * step_r
        draw_wrapped(draw, (x1 - 150, y - 13), str(text), F_CARD, fill=color, max_w=140, line_gap=2)
        draw.line((x1 - 160, y, (x0 + x1) // 2 + 60, cy - 80 + i * 24), fill=INK, width=2)


def draw_panel(draw, panel, box):
    x0, y0, x1, y1 = box
    round_rect(draw, box, radius=16, fill="#ffffff", outline="#fecaca", width=2)
    title = panel.get("title", "结构图")
    draw.rounded_rectangle((x0 + 12, y0 + 12, x0 + 230, y0 + 52), radius=10, fill="#fff1f2", outline=RED, width=2)
    draw_wrapped(draw, (x0 + 24, y0 + 20), title, F_CARD, fill=INK, max_w=200, line_gap=2)
    organ_shape(draw, panel.get("body", "generic"), (x0 + x1) // 2, (y0 + y1) // 2 + 25, float(panel.get("scale", 0.75)))
    draw_callout_labels(draw, [str(v) for v in panel.get("labels", [])], box, color=panel.get("label_color", BLUE))
    for note in panel.get("notes", [])[:3]:
        nx = int(note.get("x", x0 + 260))
        ny = int(note.get("y", y1 - 70))
        draw_wrapped(draw, (nx, ny), str(note.get("text", "")), F_SMALL, fill=note.get("color", RED), max_w=int(note.get("w", 220)))


def draw_note_box(draw, box, title, items, color="red", dashed=False):
    fill, outline = color_pair(color)
    x0, y0, x1, y1 = box
    round_rect(draw, box, radius=18, fill="#ffffff", outline=outline, width=2)
    if dashed:
        for xx in range(x0 + 8, x1 - 8, 18):
            draw.line((xx, y0, min(xx + 9, x1), y0), fill=outline, width=2)
            draw.line((xx, y1, min(xx + 9, x1), y1), fill=outline, width=2)
        for yy in range(y0 + 8, y1 - 8, 18):
            draw.line((x0, yy, x0, min(yy + 9, y1)), fill=outline, width=2)
            draw.line((x1, yy, x1, min(yy + 9, y1)), fill=outline, width=2)
    draw_wrapped(draw, (x0 + 18, y0 + 16), str(title), F_CARD, fill=outline, max_w=x1 - x0 - 36, line_gap=3)
    y = y0 + 58
    for item in items[:6]:
        prefix = "① " if y == y0 + 58 else "· "
        y = draw_wrapped(draw, (x0 + 20, y), prefix + str(item), F_SMALL, fill=INK, max_w=x1 - x0 - 40, line_gap=3) + 2


def draw_mini_card(draw, card, box):
    fill, outline = color_pair(card.get("color", "blue"))
    x0, y0, x1, y1 = box
    round_rect(draw, box, radius=16, fill="#ffffff", outline=outline, width=2)
    draw.rounded_rectangle((x0, y0, x1, y0 + 46), radius=16, fill=fill, outline=outline, width=2)
    draw_wrapped(draw, (x0 + 18, y0 + 11), str(card.get("title", "考点")), F_CARD, fill=INK, max_w=x1 - x0 - 36, line_gap=2)
    y = y0 + 62
    if card.get("body"):
        y = draw_wrapped(draw, (x0 + 18, y), str(card["body"]), F_SMALL, fill=INK, max_w=x1 - x0 - 36, line_gap=4) + 4
    for item in card.get("items", [])[:7]:
        y = draw_wrapped(draw, (x0 + 18, y), "· " + str(item), F_TINY, fill=INK, max_w=x1 - x0 - 36, line_gap=2) + 2


def draw_clinical_strip(draw, items, y0=1225, y1=1825):
    round_rect(draw, (36, y0, 1044, y1), radius=18, fill="#ffffff", outline=RED, width=2)
    draw.text((58, y0 + 16), "E. 临床相关考点", font=F_H, fill=INK)
    cols = max(1, min(4, len(items)))
    col_w = 960 // cols
    for i, item in enumerate(items[:4]):
        x = 62 + i * col_w
        draw_wrapped(draw, (x, y0 + 68), str(item.get("title", f"{i+1}. 考点")), F_CARD, fill=INK, max_w=col_w - 20, line_gap=2)
        organ_shape(draw, item.get("body", "generic"), x + col_w // 2, y0 + 155, float(item.get("scale", 0.28)))
        draw_wrapped(draw, (x + 6, y0 + 202), str(item.get("body_text", item.get("bodyText", item.get("text", "")))), F_TINY, fill=INK, max_w=col_w - 12, line_gap=2)


def render_poster(data: dict, out_path: Path):
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    title = data.get("title", "医学高频考点简笔画")
    tw, _ = text_size(draw, title, F_POSTER)
    draw.text(((W - tw) // 2, 30), title, font=F_POSTER, fill="#111827")
    draw.line((145, 105, 935, 105), fill=RED, width=5)
    if data.get("subtitle"):
        sw, _ = text_size(draw, str(data["subtitle"]), F_SUB)
        draw.text(((W - sw) // 2, 116), str(data["subtitle"]), font=F_SUB, fill=MUTED)
    draw.text((955, 32), "☆", font=font(58, True), fill=RED)

    panels = data.get("main_panels", [])
    if panels:
        draw_panel(draw, panels[0], data.get("panel_boxes", [(34, 145, 350, 720), (642, 145, 1046, 720)])[0])
    if len(panels) > 1:
        draw_panel(draw, panels[1], data.get("panel_boxes", [(34, 145, 350, 720), (642, 145, 1046, 720)])[1])

    note_boxes = data.get("note_boxes", [])
    note_positions = [(374, 245, 622, 405), (374, 425, 622, 610), (655, 600, 1030, 760)]
    for i, note in enumerate(note_boxes[:3]):
        draw_note_box(
            draw,
            note.get("box", note_positions[i]),
            note.get("title", "重点"),
            note.get("items", []),
            note.get("color", "red"),
            dashed=bool(note.get("dashed", True)),
        )

    cards = data.get("mini_cards", [])
    card_y = 790
    card_h = 370 if len(cards) <= 4 else 330
    cols = min(4, max(1, len(cards)))
    gap = 16
    card_w = (1008 - gap * (cols - 1)) // cols
    for i, card in enumerate(cards[:4]):
        x0 = 36 + i * (card_w + gap)
        draw_mini_card(draw, card, (x0, card_y, x0 + card_w, card_y + card_h))

    extra = data.get("extra_cards", [])
    if extra:
        y2 = card_y + card_h + 18
        cols2 = min(3, len(extra))
        w2 = (1008 - gap * (cols2 - 1)) // cols2
        for i, card in enumerate(extra[:3]):
            x0 = 36 + i * (w2 + gap)
            draw_mini_card(draw, card, (x0, y2, x0 + w2, y2 + 250))

    draw_clinical_strip(draw, data.get("clinical", []), int(data.get("clinical_y0", 1225)), int(data.get("clinical_y1", 1825)))
    footer = data.get("footer", "仅供医学学习与考试复习，诊疗请遵循医生与最新版指南。")
    draw_wrapped(draw, (48, 1846), footer, F_TINY, fill=MUTED, max_w=980, line_gap=2)
    img.save(out_path)


def draw_labels(draw, labels):
    for idx, item in enumerate(labels, start=1):
        x = int(item.get("x", 160))
        y = int(item.get("y", 380 + idx * 52))
        text = str(item.get("text", ""))
        color = item.get("color", BLUE)
        draw.ellipse((x - 17, y - 17, x + 17, y + 17), fill=color)
        tw, th = text_size(draw, str(idx), F_SMALL)
        draw.text((x - tw / 2, y - th / 2 - 2), str(idx), font=F_SMALL, fill="#fff")
        tx = int(item.get("tx", x + 28))
        ty = int(item.get("ty", y - 18))
        if "to" in item:
            arrow(draw, (tx, ty + 14), tuple(item["to"]), fill=color, width=3)
        draw_wrapped(draw, (tx, ty), text, F_LABEL, fill=INK, max_w=260, line_gap=5)


def draw_flow(draw, flows, y_start=860):
    if not flows:
        return y_start
    draw.text((70, y_start), "机制流程", font=F_H, fill=INK)
    y = y_start + 58
    for flow in flows[:3]:
        steps = [str(s) for s in flow][:5]
        n = len(steps)
        if n == 0:
            continue
        box_w = min(180, int((940 - (n - 1) * 36) / n))
        x = 70
        max_h = 0
        for i, step in enumerate(steps):
            round_rect(draw, (x, y, x + box_w, y + 96), 18, fill=PALE_BLUE, outline="#93c5fd")
            draw_wrapped(draw, (x + 14, y + 15), step, F_SMALL, max_w=box_w - 28, fill=INK, line_gap=3)
            max_h = max(max_h, 96)
            if i < n - 1:
                arrow(draw, (x + box_w + 5, y + 48), (x + box_w + 32, y + 48), fill=BLUE, width=4)
            x += box_w + 36
        y += max_h + 24
    return y


def draw_table(draw, table, y_start):
    if not table:
        return y_start
    headers = table.get("headers", ["考点", "关键词"])
    rows = table.get("rows", [])
    draw.text((70, y_start), "考点表", font=F_H, fill=INK)
    y = y_start + 56
    x0, x1 = 70, 1010
    cols = len(headers)
    col_w = (x1 - x0) // max(cols, 1)
    row_h = 72
    draw.rounded_rectangle((x0, y, x1, y + row_h), radius=18, fill="#dbeafe", outline="#93c5fd", width=2)
    for c, h in enumerate(headers):
        draw_wrapped(draw, (x0 + c * col_w + 14, y + 20), str(h), F_SMALL, max_w=col_w - 24, fill=INK)
    y += row_h
    for r, row in enumerate(rows[:9]):
        fill = "#ffffff" if r % 2 == 0 else "#f8fafc"
        draw.rectangle((x0, y, x1, y + row_h), fill=fill, outline=LINE, width=1)
        for c in range(cols):
            val = row[c] if c < len(row) else ""
            draw_wrapped(draw, (x0 + c * col_w + 14, y + 14), str(val), F_SMALL, max_w=col_w - 24, fill=INK)
            if c:
                draw.line((x0 + c * col_w, y, x0 + c * col_w, y + row_h), fill=LINE, width=1)
        y += row_h
    return y + 26


def draw_mindmap(draw, items, y_start):
    if not items:
        return y_start
    draw.text((70, y_start), "知识导图", font=F_H, fill=INK)
    y = y_start + 58
    colors = [PALE_BLUE, PALE_RED, PALE_GREEN, PALE_PURPLE]
    outlines = [BLUE, RED, GREEN, PURPLE]
    for i, node in enumerate(items[:6]):
        x = 70 + (i % 2) * 475
        if i and i % 2 == 0:
            y += 180
        top = y
        round_rect(draw, (x, top, x + 440, top + 156), 20, fill=colors[i % len(colors)], outline=outlines[i % len(outlines)])
        draw_wrapped(draw, (x + 18, top + 16), str(node.get("title", "")), F_LABEL, max_w=400, fill=INK)
        line_y = top + 58
        for leaf in node.get("items", [])[:4]:
            draw_wrapped(draw, (x + 28, line_y), "· " + str(leaf), F_SMALL, max_w=390, fill=INK, line_gap=2)
            line_y += 30
    return y + 186


def render(data: dict, out_path: Path):
    if data.get("mode") == "poster":
        render_poster(data, out_path)
        return
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    draw.text((56, 48), data.get("title", "医学简笔画知识图"), font=F_TITLE, fill=INK)
    subtitle = data.get("subtitle", "简笔画 + 标注 + 高频考点")
    draw.text((60, 122), subtitle, font=F_SUB, fill=MUTED)
    draw.line((56, 172, 1024, 172), fill=LINE, width=2)

    round_rect(draw, (55, 210, 1025, 810), 30, fill="#ffffff", outline="#dbeafe", width=3)
    draw.text((85, 238), data.get("diagram_title", "结构/机制简图"), font=F_H, fill=INK)
    organ_shape(draw, data.get("body", "generic"), 525, 510, 1.0)
    draw_labels(draw, data.get("labels", []))

    y = draw_flow(draw, data.get("flows", []), 845)
    y = draw_table(draw, data.get("table", {}), y + 10)
    y = draw_mindmap(draw, data.get("mindmap", []), y + 4)

    footer = data.get("footer", "仅供医学学习与考试复习，诊疗请遵循医生与最新版指南。")
    draw.line((56, 1848, 1024, 1848), fill=LINE, width=2)
    draw_wrapped(draw, (60, 1862), footer, F_SMALL, fill=MUTED, max_w=960, line_gap=4)

    img.save(out_path)


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("Usage: render_medical_doodle.py input.json output.png", file=sys.stderr)
        return 2
    data = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    render(data, Path(argv[2]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
