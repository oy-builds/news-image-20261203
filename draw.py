#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

Deterministic: fixed layout, fixed text, no randomness, no network.
Stories verified from Reuters / BBC / Indian press reporting of 3 Dec 2026.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
GREY = (90, 86, 76)
RULE = (150, 145, 130)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(f"{FD}/{name}", size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    out = []
    for para in text.split("\n"):
        out.extend(textwrap.wrap(para, width=width,
                                 break_long_words=False) or [""])
    return out


def text_block(draw, xy, lines, fnt, fill=INK, leading=None):
    x, y = xy
    lh = leading or int(fnt.size * 1.25)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def kicker(draw, x, y, label, color=RED):
    f = SANS_B(21)
    draw.text((x, y), label, font=f, fill=color)
    return y + 30


def draw_parliament(draw, x0, y0, x1, y1):
    """Simple parliament building: dome, pediment, columns."""
    draw.rectangle([x0, y0, x1, y1], fill=(232, 226, 205),
                   outline=INK, width=3)
    cx = (x0 + x1) // 2
    # dome
    draw.pieslice([cx - 70, y0 + 40, cx + 70, y0 + 150], 180, 360,
                  fill=BLUE, outline=INK, width=2)
    draw.rectangle([cx - 4, y0 + 28, cx + 4, y0 + 42], fill=INK)
    # pediment
    draw.polygon([(x0 + 30, y0 + 130), (x1 - 30, y0 + 130),
                  (cx, y0 + 92)], fill=(210, 202, 175), outline=INK)
    # columns
    for i in range(5):
        cxp = x0 + 55 + i * 52
        draw.rectangle([cxp - 9, y0 + 138, cxp + 9, y1 - 28],
                       fill=(255, 252, 240), outline=INK, width=2)
    draw.rectangle([x0 + 22, y1 - 28, x1 - 22, y1 - 12],
                   fill=(210, 202, 175), outline=INK, width=2)
    # ballot box
    bx0, by0 = x1 - 118, y1 - 96
    draw.rectangle([bx0, by0, bx0 + 84, by0 + 62], fill=RED, outline=INK,
                   width=2)
    draw.rectangle([bx0 + 30, by0 - 12, bx0 + 54, by0], fill=(255, 255, 255),
                   outline=INK, width=2)
    draw.text((bx0 + 14, by0 + 18), "VOTE", font=SANS_B(24),
              fill=(255, 255, 255))


def draw_car(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(214, 232, 240),
                   outline=INK, width=3)
    # car body
    draw.polygon([(x0 + 12, y1 - 34), (x0 + 22, y1 - 58),
                  (x0 + 46, y1 - 64), (x0 + 74, y1 - 64),
                  (x0 + 90, y1 - 40), (x0 + 96, y1 - 34)],
                 fill=BLUE, outline=INK)
    draw.rectangle([x0 + 10, y1 - 36, x0 + 96, y1 - 20],
                   fill=BLUE, outline=INK, width=2)
    for wx in (x0 + 30, x0 + 80):
        draw.ellipse([wx - 11, y1 - 26, wx + 11, y1 - 4],
                     fill=INK, outline=(255, 255, 255), width=2)
    # lightning bolt
    draw.polygon([(x1 - 26, y0 + 8), (x1 - 38, y0 + 28),
                  (x1 - 28, y0 + 28), (x1 - 36, y0 + 46),
                  (x1 - 18, y0 + 24), (x1 - 28, y0 + 24)],
                 fill=(240, 180, 30), outline=INK)


def draw_capsule(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(226, 240, 226),
                   outline=INK, width=3)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 - 10
    draw.rounded_rectangle([cx - 40, cy - 18, cx + 40, cy + 18],
                           radius=18, fill=RED, outline=INK, width=3)
    draw.rounded_rectangle([cx, cy - 18, cx + 40, cy + 18],
                           radius=18, fill=(255, 255, 255), outline=INK,
                           width=3)
    draw.line([cx, cy - 18, cx, cy + 18], fill=INK, width=2)
    draw.text((cx, cy + 26), "1x a week", font=SANS_B(16), fill=INK,
              anchor="ma")


def draw_globe(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(214, 228, 244),
                   outline=INK, width=3)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    r = 42
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 180, 220),
                 outline=INK, width=3)
    draw.ellipse([cx - 17, cy - r, cx + 17, cy + r], outline=INK, width=2)
    draw.line([cx - r, cy, cx + r, cy], fill=INK, width=2)
    draw.line([cx - r + 10, cy - 27, cx + r - 10, cy - 27], fill=INK,
              width=2)
    draw.line([cx - r + 10, cy + 27, cx + r - 10, cy + 27], fill=INK,
              width=2)
    # land blobs
    draw.ellipse([cx - 32, cy - 30, cx - 5, cy - 4], fill=(90, 160, 90))
    draw.ellipse([cx + 4, cy + 6, cx + 32, cy + 32], fill=(90, 160, 90))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=6)

    # ---- Masthead ----
    d.text((512, 26), "THE WORLD IN ONE PAGE", font=SERIF_B(64),
           fill=INK, anchor="ma")
    d.rectangle([40, 108, 984, 152], fill=RED)
    d.text((512, 112), "THURSDAY, 3 DECEMBER 2026", font=SANS_B(34),
           fill=(255, 255, 255), anchor="ma")
    d.line([40, 168, 984, 168], fill=INK, width=3)

    # ---- Lead story: India ----
    y = 186
    kicker(d, 44, y, "LEAD  ·  INDIA")
    d.text((44, 218), "India redraws", font=SERIF_B(46), fill=INK)
    d.text((44, 268), "its parliament", font=SERIF_B(46), fill=INK)
    lead = ("The Lok Sabha passes the Delimitation Bill with 363 votes: "
            "850 seats, a third reserved for women.")
    text_block(d, (44, 336), wrap(d, lead, SERIF(25), 32), SERIF(25),
               leading=33)
    draw_parliament(d, 640, 186, 980, 452)

    d.line([40, 470, 984, 470], fill=RULE, width=2)

    # ---- 2x2 grid ----
    cells = [
        ("CHINA  ·  NORTH KOREA", "Kim meets Xi in Beijing",
         "First state visit to China in 15 years; the two leaders pledge "
         "closer ties.", draw_globe),
        ("BRITAIN  ·  BUSINESS", "Electric cars hit a record",
         "Battery cars take 34.3% of new UK sales in November — a record "
         "share.", draw_car),
        ("HEALTH", "Wegovy backed for liver disease",
         "Britain's drug watchdog backs the weekly jab for serious fatty "
         "liver disease.", draw_capsule),
        ("UNITED NATIONS", "Race for UN chief is stuck",
         "The race for Secretary-General stalls as Nusseibeh gains ground; "
         "Espinosa quits.", draw_globe),
    ]
    cw, ch = 462, 196
    for i, (kick, head, body, icon) in enumerate(cells):
        cx0 = 44 + (i % 2) * 480
        cy0 = 492 + (i // 2) * 212
        d.rectangle([cx0, cy0, cx0 + cw, cy0 + ch], outline=RULE, width=2)
        kicker(d, cx0 + 14, cy0 + 10, kick)
        hl = wrap(d, head, SERIF_B(26), 17)
        text_block(d, (cx0 + 14, cy0 + 42), hl, SERIF_B(26), leading=30)
        bl = wrap(d, body, SANS(18), 25)
        text_block(d, (cx0 + 14, cy0 + 42 + len(hl) * 30 + 6), bl, SANS(18),
                   fill=(40, 40, 40), leading=23)
        icon(d, cx0 + cw - 118, cy0 + 14, cx0 + cw - 14, cy0 + 118)

    # ---- Footer briefs ----
    d.line([40, 928, 984, 928], fill=INK, width=3)
    d.text((44, 942), "ALSO TODAY", font=SANS_B(20), fill=RED)
    briefs = ("India–NZ Test drawn, series 0–0  ·  Putin meets Pakistan's "
              "PM in Moscow  ·  'Slopaganda' is Oxford's Word of the Year")
    text_block(d, (44, 968), wrap(d, briefs, SANS(19), 62), SANS(19),
               leading=24)

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
