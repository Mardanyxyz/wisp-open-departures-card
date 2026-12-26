"""Render the Wisp Open golf card as a split-flap departure board.

Byte counts are measured from the practice programs in holes/ at render
time, so the card can never claim a number the repo does not contain.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
HOLES = [
    ("HOLE 1", "FIZZBUZZ", "hole1_fizzbuzz.py"),
    ("HOLE 2", "PRIMES", "hole2_primes.py"),
    ("HOLE 3", "REVERSE", "hole3_reverse.py"),
    ("HOLE 4", "FIBONACCI", "hole4_fibonacci.py"),
    ("HOLE 5", "VOWELS", "hole5_vowels.py"),
]

BG = (13, 18, 15)
PANEL = (22, 29, 25)
TILE = (30, 38, 33)
LINE = (58, 72, 62)
CREAM = (244, 238, 220)
AMBER = (255, 176, 32)
GREEN = (94, 200, 130)
MUTED = (150, 163, 152)

SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def spaced(draw, xy, text, fnt, fill, tracking=6):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x - tracking


def spaced_width(draw, text, fnt, tracking=6):
    return sum(draw.textlength(c, font=fnt) + tracking for c in text) - tracking


def main():
    rows = [(h, name, os.path.getsize(os.path.join(HERE, "holes", f)))
            for h, name, f in HOLES]
    total = sum(b for _, _, b in rows)

    img = Image.new("RGB", (1024, 1024), BG)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([36, 36, 988, 988], 28, fill=PANEL, outline=LINE, width=3)

    # Header: tournament, title, golfer.
    spaced(d, (72, 66), "THE WISP OPEN · GOLF CARD", font(SANS, 30), AMBER, 7)
    d.text((70, 108), "DEPARTURES", font=font(SANS, 104), fill=CREAM)
    d.text((72, 232), "golfer  ", font=font(SANS_R, 38), fill=MUTED)
    w = d.textlength("golfer  ", font=font(SANS_R, 38))
    d.text((72 + w, 228), "MARDANYXYZ", font=font(SANS, 42), fill=GREEN)
    w2 = d.textlength("MARDANYXYZ", font=font(SANS, 42))
    d.text((72 + w + w2, 232), "  ·  5 holes solved",
           font=font(SANS_R, 38), fill=MUTED)

    # Wisp orb with a dotted trail arcing to a flag, top right.
    import math
    for i in range(26):
        t = i / 25
        x = 772 + 138 * t
        y = 196 - 104 * math.sin(math.pi * t) - 30 * t
        r = 3 + 5 * t
        d.ellipse([x - r, y - r, x + r, y + r], fill=(120, 220, 170))
    d.ellipse([892, 62, 944, 114], fill=(190, 255, 220))
    d.ellipse([904, 74, 932, 102], fill=(255, 255, 245))
    d.line([918, 114, 918, 196], fill=CREAM, width=5)
    d.polygon([(918, 118), (966, 132), (918, 148)], fill=AMBER)
    d.ellipse([862, 190, 974, 214], fill=(38, 92, 58))

    # Column headers.
    y = 306
    spaced(d, (76, y), "HOLE", font(SANS, 26), MUTED, 5)
    spaced(d, (300, y), "PROBLEM", font(SANS, 26), MUTED, 5)
    hdr = "BYTES"
    spaced(d, (948 - spaced_width(d, hdr, font(SANS, 26), 5), y),
           hdr, font(SANS, 26), MUTED, 5)
    d.line([72, y + 44, 952, y + 44], fill=LINE, width=2)

    # Split-flap rows.
    y = 360
    for hole, name, nbytes in rows:
        d.rounded_rectangle([72, y, 952, y + 78], 12, fill=TILE)
        d.line([72, y + 39, 952, y + 39], fill=(16, 21, 18), width=3)
        d.text((96, y + 16), hole, font=font(MONO, 40), fill=GREEN)
        d.text((300, y + 14), name, font=font(SANS, 44), fill=CREAM)
        num = str(nbytes)
        nf = font(MONO, 58)
        d.text((948 - d.textlength(num, font=nf), y + 8), num,
               font=nf, fill=AMBER)
        y += 92

    # Total bar.
    y += 2
    d.rounded_rectangle([72, y, 952, y + 88], 14, fill=AMBER)
    label = f"TOTAL  {total} BYTES"
    tf = font(SANS, 56)
    d.text(((1024 - d.textlength(label, font=tf)) / 2, y + 14),
           label, font=tf, fill=(20, 18, 8))
    y += 106
    note = "Local practice round · programs in the repo · bytes measured"
    nf2 = font(SANS_R, 27)
    d.text(((1024 - d.textlength(note, font=nf2)) / 2, y),
           note, font=nf2, fill=MUTED)

    out = os.path.join(HERE, "card.png")
    img.save(out, optimize=True)
    print(out, img.size, os.path.getsize(out), "bytes; total", total)


if __name__ == "__main__":
    main()
