#!/usr/bin/env python3
"""Draw the 28 November 2026 front page: THE WORLD IN ONE DAY.

A newspaper-style summary image (1024x1024 PNG) drawn with Pillow only:
no photos, no network, every pixel produced by this script.
Lead story: the blast beside a school in Kunar, Afghanistan.
Six more stories below, then a Spain election strip.
Run: python3 draw_image.py  -> writes entry.png beside this file.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 24)
NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
DARK = (28, 28, 34)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def burst(draw, cx, cy, r1, r2, n, color):
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=color)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((512, 46), "THE WORLD IN ONE DAY", font=font(SERIF, 58),
       fill=(255, 255, 255), anchor="mm")
d.text((512, 94), "SATURDAY  ·  28 NOVEMBER 2026", font=font(SANS_B, 26),
       fill=GOLD, anchor="mm")
d.line([0, 118, W, 118], fill=GOLD, width=4)

# ---- lead panel: dawn over the Kunar valley, school, depot blast ----
LX, LY, LW, LH = 28, 136, 968, 372
# dawn sky gradient, pale at the horizon
for i in range(LH):
    t = i / LH
    d.line([LX, LY + i, LX + LW, LY + i],
           fill=(46 + int(120 * t), 44 + int(70 * t), 74 + int(20 * t)))
# far mountain ridge
ridge = [(LX, LY + 260), (LX + 130, LY + 190), (LX + 260, LY + 248),
         (LX + 400, LY + 178), (LX + 540, LY + 252), (LX + 680, LY + 196),
         (LX + 820, LY + 254), (LX + LW, LY + 210), (LX + LW, LY + LH),
         (LX, LY + LH)]
d.polygon(ridge, fill=(34, 32, 48))
# near ridge
ridge2 = [(LX, LY + 300), (LX + 160, LY + 250), (LX + 330, LY + 296),
          (LX + 520, LY + 258), (LX + 700, LY + 300), (LX + 860, LY + 262),
          (LX + LW, LY + 300), (LX + LW, LY + LH), (LX, LY + LH)]
d.polygon(ridge2, fill=(24, 23, 34))
# ground
d.rectangle([LX, LY + 300, LX + LW, LY + LH], fill=(18, 17, 26))
# school building, left, lit windows
d.rectangle([LX + 90, LY + 250, LX + 300, LY + 300], fill=(14, 14, 20))
d.rectangle([LX + 90, LY + 240, LX + 300, LY + 252], fill=(14, 14, 20))
for wx in range(LX + 112, LX + 290, 34):
    d.rectangle([wx, LY + 266, wx + 16, LY + 284], fill=(255, 214, 120))
# depot shed, right, at the blast
d.rectangle([LX + 690, LY + 272, LX + 800, LY + 300], fill=(14, 14, 20))
# explosion burst above the depot (right side, clear of the headline)
burst(d, 760, 380, 70, 40, 14, (255, 176, 32))
burst(d, 760, 380, 46, 26, 12, (255, 220, 90))
burst(d, 760, 380, 26, 14, 10, (255, 244, 190))
# smoke column rising from the blast
for i, (sx, sy, sr) in enumerate([(760, 296, 22), (746, 260, 28),
                                  (762, 226, 34)]):
    d.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2],
              fill=(110 + i * 14, 104 + i * 12, 112 + i * 12))
# lead headline over the panel, clear of the burst
d.text((LX + 30, LY + 22), "SCHOOL BLAST KILLS 10", font=font(SERIF, 52),
       fill=(255, 255, 255))
d.text((LX + 30, LY + 92), "Mining depot explodes beside classrooms",
       font=font(SANS_B, 27), fill=(255, 214, 120))
d.text((LX + 30, LY + 128), "in Kunar, Afghanistan — 110 hurt",
       font=font(SANS_B, 27), fill=(255, 214, 120))
d.rectangle([LX + 30, LY + 330, LX + 640, LY + 366], fill=(0, 0, 0))
d.text((LX + 44, LY + 348), "Most of the wounded are children",
       font=font(SANS_B, 22), fill=(255, 255, 255), anchor="lm")

# ---- "also today" divider ----
d.text((28, 536), "ALSO TODAY", font=font(SANS_B, 24), fill=RED)
d.line([208, 550, 996, 550], fill=RED, width=3)

# ---- six story cards, 3 columns x 2 rows ----
CARDS = [
    ("MYANMAR", (178, 34, 34), "Wedding venue hit in airstrike",
     "~20 killed, children among them"),
    ("UKRAINE", (20, 33, 61), "Russia claims 1,246 drones downed",
     "Record overnight barrage; 9 killed"),
    ("RIYADH", (34, 90, 60), "Houthi missile at Riyadh stopped",
     "Third weapon type fired in 72 hours"),
    ("TAIWAN", (96, 58, 140), "Opposition holds Taipei",
     "KMT keeps capital; DPP gains seats"),
    ("AUSTRALIA", (150, 84, 0), "Labor loses Victoria after 12 years",
     "Coalition landslide; Wilson to lead"),
    ("KENYA", (60, 60, 70), "Cult leader guilty over 123 deaths",
     "Mackenzie convicted in Shakahola case"),
]
CW, CH, GX, GY = 312, 168, 16, 16
x0, y0 = 28, 566
for i, (tag, color, head, sub) in enumerate(CARDS):
    cx = x0 + (i % 3) * (CW + GX)
    cy = y0 + (i // 3) * (CH + GY)
    d.rectangle([cx, cy, cx + CW, cy + CH], fill=(255, 255, 255),
                outline=(200, 196, 184), width=2)
    d.rectangle([cx, cy, cx + CW, cy + 34], fill=color)
    d.text((cx + 12, cy + 17), tag, font=font(SANS_B, 20),
           fill=(255, 255, 255), anchor="lm")
    lines = wrap(d, head, font(SANS_B, 25), CW - 24)
    y = cy + 46
    for ln in lines[:2]:
        d.text((cx + 12, y), ln, font=font(SANS_B, 25), fill=INK)
        y += 30
    sublines = wrap(d, sub, font(SANS, 17), CW - 24)
    sy = cy + CH - 50
    for ln in sublines[:2]:
        d.text((cx + 12, sy), ln, font=font(SANS, 17), fill=(90, 90, 96))
        sy += 21

# ---- footer: Spain strip + sources ----
d.rectangle([0, 952, W, H], fill=NAVY)
d.text((28, 988), "SPAIN VOTES SUNDAY: right leads polls",
       font=font(SANS_B, 22), fill=(255, 255, 255), anchor="lm")
d.text((996, 988), "BBC · Al Jazeera · Reuters · AP",
       font=font(SANS, 18), fill=(200, 200, 210), anchor="rm")

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
