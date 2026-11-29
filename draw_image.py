#!/usr/bin/env python3
"""Draw the front page for 28 November 2026.

Everything is drawn with Pillow: no photographs, no network, no clock,
no randomness. Running this script twice produces byte-identical output.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(HERE, "entry.png")

PAGE_W = 1024
PAGE_H = 1024

PAPER = (246, 241, 230)
INK = (28, 28, 28)
NAVY = (22, 35, 63)
GOLD = (198, 158, 62)
CARD = (255, 255, 255)
MUTED = (96, 96, 96)
RED = (163, 31, 31)
SKY = (214, 228, 238)
RIDGE = (94, 110, 128)
GROUND = (122, 102, 78)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def load_font(name, size):
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def serif_bold(size):
    return load_font("DejaVuSerif-Bold.ttf", size)


def sans(size):
    return load_font("DejaVuSans.ttf", size)


def sans_bold(size):
    return load_font("DejaVuSans-Bold.ttf", size)


def wrap_text(draw, text, font, max_width):
    """Split text into lines that fit max_width, word by word."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_lines(draw, lines, x, y, font, fill, spacing):
    """Draw stacked lines; return the y just below the last line."""
    cursor = y
    for line in lines:
        draw.text((x, cursor), line, font=font, fill=fill)
        cursor += font.size + spacing
    return cursor


def spaced_text(draw, centre_x, y, text, font, fill, gap):
    """Draw uppercase text with extra space between letters."""
    widths = [draw.textlength(ch, font=font) for ch in text]
    total = sum(widths) + gap * (len(text) - 1)
    x = centre_x - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += w + gap
    return total


def paint_sky(canvas, box):
    """Paint the lead illustration: ridge, school, blast and smoke."""
    x0, y0, x1, y1 = box
    canvas.rectangle(box, fill=SKY)
    # Distant ridge line.
    ridge = [
        (x0, y1 - 58), (x0 + 110, y1 - 118), (x0 + 210, y1 - 74),
        (x0 + 330, y1 - 128), (x0 + 470, y1 - 80), (x0 + 590, y1 - 122),
        (x0 + 720, y1 - 70), (x1, y1 - 104), (x1, y1), (x0, y1),
    ]
    canvas.polygon(ridge, fill=RIDGE)
    # Ground strip.
    canvas.rectangle([x0, y1 - 34, x1, y1], fill=GROUND)
    # School block with lit windows.
    sx, sy, sw, sh = x0 + 44, y1 - 118, 240, 84
    canvas.rectangle([sx, sy, sx + sw, sy + sh], fill=(58, 52, 44))
    canvas.rectangle([sx, sy, sx + sw, sy + 10], fill=(38, 34, 28))
    for row in range(2):
        for col in range(5):
            wx = sx + 18 + col * 44
            wy = sy + 24 + row * 30
            canvas.rectangle([wx, wy, wx + 24, wy + 18], fill=(255, 214, 120))
    # Blast starburst above the school's far end, kept low so the
    # burst and its smoke stay inside the illustration panel.
    bx, by = sx + sw + 96, sy + 34
    burst = []
    for step in range(24):
        ang = math.pi * step / 12
        rad = 58 if step % 2 == 0 else 26
        burst.append((bx + rad * math.cos(ang), by + rad * math.sin(ang)))
    canvas.polygon(burst, fill=(232, 122, 26))
    canvas.ellipse([bx - 30, by - 30, bx + 30, by + 30], fill=(255, 196, 66))
    canvas.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=(255, 240, 180))
    # Smoke plumes drifting up and right, tops kept at or below the
    # panel's top edge so they never cover the masthead date line.
    for cx, cy, r in [(bx + 64, by - 24, 18), (bx + 102, by - 38, 24),
                      (bx + 142, by - 44, 24), (bx + 184, by - 48, 20)]:
        canvas.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 120, 118))


def paint_card(canvas, box, tag, tag_colour, headline, summary):
    """One supporting-news card: coloured tag, headline, summary."""
    x0, y0, x1, y1 = box
    canvas.rectangle(box, fill=CARD, outline=(190, 184, 170), width=1)
    canvas.rectangle([x0, y0, x0 + 6, y1], fill=tag_colour)
    inner_x = x0 + 22
    inner_w = x1 - inner_x - 16
    tag_font = sans_bold(17)
    head_font = serif_bold(23)
    body_font = sans(17)
    canvas.text((inner_x, y0 + 12), tag, font=tag_font, fill=tag_colour)
    head_lines = wrap_text(canvas, headline, head_font, inner_w)
    cursor = draw_lines(canvas, head_lines, inner_x, y0 + 38, head_font,
                        INK, 2)
    body_lines = wrap_text(canvas, summary, body_font, inner_w)
    draw_lines(canvas, body_lines, inner_x, cursor + 4, body_font, MUTED, 2)


def build_page():
    page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    canvas = ImageDraw.Draw(page)

    # Masthead.
    canvas.rectangle([0, 0, PAGE_W, 128], fill=NAVY)
    title_font = serif_bold(56)
    canvas.text((PAGE_W / 2, 22), "THE WORLD IN ONE DAY",
                font=title_font, fill=(250, 246, 236), anchor="ma")
    date_font = sans(23)
    spaced_text(canvas, PAGE_W / 2, 88, "SATURDAY, 28 NOVEMBER 2026",
                date_font, GOLD, 4)
    canvas.rectangle([0, 128, PAGE_W, 133], fill=GOLD)

    # Lead story card.
    lx0, ly0, lx1, ly1 = 36, 150, 988, 512
    canvas.rectangle([lx0, ly0, lx1, ly1], fill=CARD,
                     outline=(190, 184, 170), width=2)
    paint_sky(canvas, (lx0 + 16, ly0 + 16, lx1 - 16, ly0 + 168))
    kicker_font = sans_bold(19)
    canvas.text((lx0 + 22, ly0 + 182), "KUNAR, AFGHANISTAN",
                font=kicker_font, fill=RED)
    head_font = serif_bold(40)
    head = "Blast at depot beside school kills 10 pupils"
    head_lines = wrap_text(canvas, head, head_font, lx1 - lx0 - 44)
    cursor = draw_lines(canvas, head_lines, lx0 + 22, ly0 + 210, head_font,
                        INK, 4)
    dek_font = sans(21)
    dek = ("Around 110 people are hurt, most of them children. Taliban "
           "officials blame negligence at the explosives store in Asadabad.")
    dek_lines = wrap_text(canvas, dek, dek_font, lx1 - lx0 - 44)
    draw_lines(canvas, dek_lines, lx0 + 22, cursor + 6, dek_font, MUTED, 3)

    # Six supporting cards, two columns by three rows.
    stories = [
        ("MYANMAR", RED, "Airstrike hits wedding reception",
         "About 20 people are killed in an air attack on a wedding gathering."),
        ("UKRAINE", (24, 84, 150), "Russia claims record drone toll",
         "Moscow says it shot down 1,246 Ukrainian drones in a single day."),
        ("RIYADH", (120, 72, 20), "Houthi missile intercepted",
         "A missile fired towards Riyadh is shot down before it reaches the city."),
        ("TAIWAN", (26, 110, 80), "KMT holds on to Taipei",
         "The opposition Kuomintang keeps control of the capital in local elections."),
        ("AUSTRALIA", (150, 60, 120), "Labor loses Victoria",
         "After 12 years in power, Labor is voted out in the state of Victoria."),
        ("KENYA", (90, 90, 90), "Cult leader convicted",
         "Paul Mackenzie is found guilty over the deaths of 123 followers."),
    ]
    card_w = 466
    card_h = 128
    for idx, (tag, colour, headline, summary) in enumerate(stories):
        col = idx % 2
        row = idx // 2
        cx0 = 36 + col * (card_w + 20)
        cy0 = 528 + row * (card_h + 12)
        paint_card(canvas, (cx0, cy0, cx0 + card_w, cy0 + card_h),
                   tag, colour, headline, summary)

    # Footer line.
    foot_font = sans(18)
    foot = ("ALSO: Spain votes on Sunday \u2014 the right leads the polls"
            "  \u2022  THE WORLD IN ONE DAY")
    canvas.text((PAGE_W / 2, 962), foot, font=foot_font, fill=MUTED,
                anchor="ma")
    return page


def main():
    page = build_page()
    page.save(OUT_PATH, format="PNG")
    print("wrote", OUT_PATH)


if __name__ == "__main__":
    main()
