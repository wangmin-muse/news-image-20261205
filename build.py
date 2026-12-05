#!/usr/bin/env python3
"""Build entry.png: one image that sums up the world news of Saturday 5 December 2026.

Layout: a dated newspaper-style front page. A six-panel editorial collage
(collage.png, generated for this entry) is sliced into its six scenes, and
each scene gets a place line and a short factual headline underneath:

  1. Strait of Hormuz — a US F-16 crashed at sea; the pilot was rescued;
     Iran claimed the jet was downed by friendly fire.
  2. Kyiv — a Russian missile hit a shopping centre; at least 4 killed.
  3. Fujian, China — a truck fire in a highway tunnel killed 26.
  4. Balochistan, Pakistan — gunmen stormed the Reko Diq mine camp:
     5 killed, hostages seized.
  5. Sarov, Russia — an explosion at a nuclear research centre killed 5.
  6. Washington — Trump named Mike Waltz White House press secretary.

A bottom strip adds the day's market slide, the scheduled execution of the
Fort Hood shooter, and the post-quantum cryptography security panic.
All stories were reported on 5 December 2026 and cross-checked against
several news digests of that day. Output: entry.png, 1024x1024, <= 1 MiB
(a JPEG under the .png name when the PNG would exceed the cap, which the
contest rules expressly allow: the file is told apart by its first bytes).
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W = H = 1024
BG = (13, 19, 32)
PANEL = (19, 30, 51)
INK = (247, 243, 234)
AMBER = (232, 163, 61)
BORDER = (49, 64, 94)

FONT_DIR = "/usr/share/fonts/truetype/noto"
BLACK = f"{FONT_DIR}/NotoSans-Black.ttf"
BOLD = f"{FONT_DIR}/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(draw, text, path, start, max_width, min_size=14):
    size = start
    while size > min_size:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_width:
            return f
        size -= 1
    return font(path, min_size)


def centered(draw, text, y, f, fill):
    w = draw.textlength(text, font=f)
    draw.text(((W - w) / 2, y), text, font=f, fill=fill)


def wrap(draw, text, f, max_width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=f) <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("STRAIT OF HORMUZ", "US F-16 crashes at sea; pilot rescued. Iran claims friendly fire"),
    ("KYIV · UKRAINE", "Russian missile hits a shopping centre; at least 4 killed"),
    ("FUJIAN · CHINA", "Truck fire in a highway tunnel kills 26"),
    ("BALOCHISTAN · PAKISTAN", "Gunmen storm Reko Diq mine camp: 5 killed, hostages seized"),
    ("SAROV · RUSSIA", "Explosion at a nuclear research centre kills 5"),
    ("WASHINGTON · USA", "Trump names Mike Waltz White House press secretary"),
]

TICKER = [
    "Markets slide: Nasdaq -2.4% \u00b7 Nikkei -2.7% \u00b7 S&P 500 -1.5%",
    "Fort Hood shooter's execution set for today",
    "Post-quantum crypto alert sparks a security panic",
]


def slice_cells(collage):
    cw, ch = collage.width // 3, collage.height // 2
    cells = []
    for i in range(2):
        for j in range(3):
            box = (j * cw + 12, i * ch + 12, (j + 1) * cw - 12, (i + 1) * ch - 12)
            cells.append(collage.crop(box))
    return cells


def main():
    collage = Image.open(HERE / "collage.png").convert("RGB")
    cells = slice_cells(collage)
    page = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(page)

    # Header: the day, named loud and clear.
    centered(draw, "T H E   W O R L D   I N   O N E   D A Y", 16, font(BOLD, 24), AMBER)
    title_f = fit_font(draw, "SATURDAY 5 DECEMBER 2026", BLACK, 60, 980)
    centered(draw, "SATURDAY 5 DECEMBER 2026", 46, title_f, INK)
    draw.rectangle([32, 116, W - 32, 119], fill=AMBER)

    # Six story tiles: image, place line, headline.
    tile_w, img_h, label_h = 322, 280, 96
    xs = [16, 16 + tile_w + 13, 16 + 2 * (tile_w + 13)]
    ys = [128, 522]
    for idx, (place, headline) in enumerate(STORIES):
        x, y = xs[idx % 3], ys[idx // 3]
        cell = cells[idx].resize((tile_w, tile_w))
        cell = cell.crop((0, (tile_w - img_h) // 2, tile_w, (tile_w + img_h) // 2))
        page.paste(cell, (x, y))
        draw.rectangle([x, y, x + tile_w - 1, y + img_h - 1], outline=BORDER, width=2)
        ly = y + img_h + 6
        pf = fit_font(draw, place, BLACK, 23, tile_w)
        draw.text((x, ly), place, font=pf, fill=AMBER)
        hf = font(BOLD, 21)
        for line in wrap(draw, headline, hf, tile_w)[:3]:
            ly += 25
            draw.text((x, ly), line, font=hf, fill=INK)

    # Bottom strip: the rest of the day in two lines.
    draw.rectangle([0, 916, W, H], fill=PANEL)
    draw.text((24, 924), "ALSO THAT DAY", font=font(BLACK, 19), fill=AMBER)
    tf = font(BOLD, 20)
    ty = 950
    for line in TICKER:
        draw.text((24, ty), line, font=tf, fill=INK)
        ty += 24

    out = HERE / "entry.png"
    page.save(out, format="PNG", optimize=True)
    if out.stat().st_size > 1_048_576:
        for quality in (90, 86, 82, 78):
            page.save(out, format="JPEG", quality=quality, optimize=True)
            if out.stat().st_size <= 1_048_576:
                break
    print(f"entry.png: {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
