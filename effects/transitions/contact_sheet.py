#!/usr/bin/env python3
"""Tile rendered transition stills into labelled contact sheets.

Usage: contact_sheet.py <stills-dir> <out-dir> [name ...]
Writes contact-1.png and contact-2.png (5 columns, up to 20 tiles each).
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

TW, TH, PAD, LABEL_H = 320, 180, 8, 26
COLS, ROWS = 5, 4
PER_SHEET = COLS * ROWS


def font(size: int):
    for p in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_sheet(items, out_path):
    rows = max(1, (len(items) + COLS - 1) // COLS)
    cell_w = TW + PAD
    cell_h = TH + LABEL_H + PAD
    sheet = Image.new("RGB", (COLS * cell_w + PAD, rows * cell_h + PAD), (16, 16, 22))
    draw = ImageDraw.Draw(sheet)
    f = font(15)
    for i, (name, path) in enumerate(items):
        col = i % COLS
        row = i // COLS
        x = PAD + col * cell_w
        y = PAD + row * cell_h
        try:
            im = Image.open(path).convert("RGB").resize((TW, TH), Image.LANCZOS)
            sheet.paste(im, (x, y))
        except Exception as e:  # pragma: no cover - missing still
            draw.rectangle([x, y, x + TW, y + TH], fill=(60, 20, 20))
            draw.text((x + 8, y + 8), f"missing: {e}", fill=(255, 180, 180), font=f)
        draw.text((x + 2, y + TH + 4), name, fill=(240, 240, 248), font=f)
        draw.rectangle([x - 1, y - 1, x + TW, y + TH], outline=(50, 50, 68))
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    sheet.save(out_path)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 1
    stills_dir, out_dir = sys.argv[1], sys.argv[2]
    names = sys.argv[3:]
    if not names:
        names = sorted(f[:-4] for f in os.listdir(stills_dir) if f.endswith(".png"))
    items = [(n, os.path.join(stills_dir, n + ".png")) for n in names]
    for idx in range(0, len(items), PER_SHEET):
        chunk = items[idx:idx + PER_SHEET]
        out = os.path.join(out_dir, f"contact-{idx // PER_SHEET + 1}.png")
        make_sheet(chunk, out)
        print("wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
