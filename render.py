#!/usr/bin/env python3
"""Render the 3 December 2026 world-news front page (1024x1024 PNG).

Drawn entirely with PIL primitives and DejaVu fonts. No external images.
Stories verified against BBC / Reuters / AFP / Al Jazeera roundups of
3 December 2026 (see README for sources).
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 20, 26)
NAVY = (16, 34, 64)
RED = (178, 34, 34)
GOLD = (196, 148, 44)
GREY = (90, 92, 98)
LIGHT = (233, 228, 216)
BLUE = (38, 84, 138)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=None):
    lh = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x, y, w, color=INK, width=2):
    draw.line([(x, y), (x + w, y)], fill=color, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((512, 26), "THE WORLD IN ONE DAY", font=font(SERIF_B, 58),
       fill=(250, 246, 236), anchor="ma")
d.text((512, 92), "THURSDAY  3  DECEMBER  2026", font=font(SANS_B, 24),
       fill=GOLD, anchor="ma")
rule(d, 24, 130, W - 48, RED, 5)

# ---- lead story: Kyiv ----
d.text((24, 148), "KYIV UNDER ATTACK", font=font(SERIF_B, 50), fill=RED)
y = para(d, 24, 222,
         "Russian drone and missile strikes kill at least 24 people across "
         "Ukraine \u2014 10 of them in the Kyiv area \u2014 and damage the "
         "German embassy in the capital.",
         font(SERIF, 27), 620)
d.text((24, y + 8), "UKRAINE  \u2022  NATO MEETS IN BRUSSELS",
       font=font(SANS_B, 19), fill=GREY)

# Kyiv skyline panel (drawn, right of lead text)
px, py, pw, ph = 668, 150, 332, 218
d.rectangle([px, py, px + pw, py + ph], fill=(28, 30, 44))
# night sky, stars
for sx, sy in [(700, 170), (760, 160), (830, 180), (900, 165), (960, 185),
               (720, 200), (860, 205), (940, 155), (790, 225)]:
    d.ellipse([sx, sy, sx + 3, sy + 3], fill=(240, 230, 180))
# buildings
buildings = [(668, 300, 716, 368), (720, 280, 762, 368), (766, 310, 812, 368),
             (816, 268, 856, 368), (860, 296, 906, 368), (910, 282, 950, 368),
             (954, 312, 1000, 368)]
for x0, y0, x1, y1 in buildings:
    d.rectangle([x0, y0, x1, y1], fill=(52, 56, 78))
    for wy in range(y0 + 14, y1 - 8, 22):
        for wx in range(x0 + 8, x1 - 8, 18):
            d.rectangle([wx, wy, wx + 7, wy + 10], fill=(250, 210, 110))
# flames and smoke over the skyline
for fx, fy, fr in [(742, 272, 16), (836, 258, 20), (928, 274, 14)]:
    d.polygon([(fx - fr, fy + 18), (fx, fy - 16), (fx + fr, fy + 18)],
              fill=(235, 120, 30))
    d.polygon([(fx - fr // 2, fy + 18), (fx, fy - 4), (fx + fr // 2, fy + 18)],
              fill=(250, 200, 60))
for cx, cy, cr in [(742, 240, 22), (836, 222, 26), (928, 244, 20)]:
    d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=(120, 118, 122))
d.text((px + 8, py + ph - 30), "KYIV  \u2022  STRIKES OVERNIGHT",
       font=font(SANS_B, 17), fill=(250, 246, 236))

rule(d, 24, 392, W - 48, INK, 2)

# ---- second row: three stories ----
def card(x, y, w, tag, headline, body, accent):
    d.rectangle([x, y, x + w, y + 236], outline=GREY, width=2)
    d.rectangle([x, y, x + w, y + 34], fill=accent)
    d.text((x + 12, y + 6), tag, font=font(SANS_B, 18), fill=(255, 255, 255))
    yy = para(d, x + 12, y + 46, headline, font(SERIF_B, 24), w - 24)
    para(d, x + 12, yy + 4, body, font(SANS, 17), w - 24, fill=(52, 54, 60),
         leading=21)

card(24, 412, 312, "OBITUARY", "Buffett dies at 96",
     "Warren Buffett, the \u201cOracle of Omaha\u201d, dies aged 96. "
     "Investors worldwide pay tribute to a lifetime of patience.",
     NAVY)
card(356, 412, 312, "ASIA", "Kim meets Xi in Beijing",
     "Kim Jong Un makes his first state visit to China, pledging "
     "closer ties with Xi Jinping.",
     BLUE)
card(688, 412, 312, "ENERGY", "Hormuz attack lifts oil",
     "An LNG carrier is hit by a projectile in the Strait of Hormuz. "
     "Brent settles at $95.43 a barrel. Trump says the US no longer "
     "seeks an Iran deal.",
     RED)

rule(d, 24, 654, W - 48, INK, 2)

# ---- third row: three more stories ----
card(24, 674, 312, "WASHINGTON", "Rubio warns of wider war",
     "The US secretary of state warns the Ukraine war could spill "
     "beyond its borders, with \u201cunimaginable\u201d dangers.",
     NAVY)
card(356, 674, 312, "TECH", "Nvidia lawyer contradicts Huang",
     "Nvidia\u2019s top lawyer is grilled for nine hours over how its "
     "AI chips reached China; lawmakers say he contradicted CEO Huang.",
     BLUE)
card(688, 674, 312, "MIDDLE EAST", "Israel moves on two fronts",
     "Eisenkot seals coalition deals and moves closer to replacing "
     "Netanyahu, while Israeli troops demolish six settler outposts "
     "in the West Bank.",
     RED)

rule(d, 24, 916, W - 48, INK, 2)

# ---- footer ----
d.text((512, 930), "ALSO: Trump urges a $1.5 trillion military budget  \u2022  "
                  "US Supreme Court weighs AR-15 bans  \u2022  Google invests $17bn in Georgia",
       font=font(SANS, 15), fill=GREY, anchor="ma")
d.text((512, 968), "Sources: BBC News, Reuters, AFP, Al Jazeera  \u2022  3 December 2026",
       font=font(SANS, 17), fill=GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
