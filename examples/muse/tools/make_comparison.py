#!/usr/bin/env python3
"""Build the labelled contact sheet and the reference-vs-rebuild comparison for examples/muse.

    python3 examples/muse/tools/make_comparison.py \
        --video demos/muse-rebuild.mp4 \
        --contact demos/muse-rebuild-contact-sheet.png \
        --side demos/muse-side-by-side.png \
        [--ref /path/to/BLMO-2/stills]

Frames are extracted at the reference teardown's key timestamps (reference stills are named
full_<mm.ss>.png). The --ref sheet lays 12 moments side by side: reference left, rebuild right.
Requires ffmpeg on PATH and Pillow.
"""
import argparse
import os
import subprocess
import tempfile
from PIL import Image, ImageDraw

TIMESTAMPS = [
    "00.90", "02.50", "04.70", "06.40", "07.85", "08.80", "10.45", "11.50",
    "13.60", "15.10", "16.55", "18.30", "19.10", "20.80", "21.70", "22.35",
    "23.90", "24.80", "26.70", "28.20", "31.40", "32.50", "33.30", "34.00",
]
SIDE_BY_SIDE = [
    "00.90", "02.50", "04.70", "06.40", "07.85", "08.80", "11.50",
    "13.60", "15.10", "16.55", "18.30", "19.10", "20.80", "23.90",
    "24.80", "26.70", "28.20", "31.40", "32.50", "33.30",
]


def extract(video: str, stamp: str, out_dir: str) -> str:
    sec = float(stamp)
    path = os.path.join(out_dir, f"frame_{stamp}.png")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-ss", f"{sec:.3f}", "-i", video, "-frames:v", "1", path,
    ], check=True)
    return path


def label(draw: ImageDraw.ImageDraw, x: int, y: int, text: str) -> None:
    w = 8 + 7 * len(text)
    draw.rectangle([x, y, x + w, y + 18], fill="black")
    draw.text((x + 4, y + 3), text, fill="white")


def contact_sheet(frames: dict, out: str, cols: int = 4, tw: int = 480, th: int = 270) -> None:
    rows = (len(TIMESTAMPS) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), "black")
    draw = ImageDraw.Draw(sheet)
    for i, stamp in enumerate(TIMESTAMPS):
        im = Image.open(frames[stamp]).convert("RGB").resize((tw, th))
        x, y = (i % cols) * tw, (i // cols) * th
        sheet.paste(im, (x, y))
        label(draw, x, y, f"{stamp} s")
    sheet.save(out)


def side_by_side(frames: dict, ref_dir: str, out: str, cols: int = 2, tw: int = 480, th: int = 270) -> None:
    rows = (len(SIDE_BY_SIDE) + cols - 1) // cols
    cw, ch = tw * 2 + 8, th
    sheet = Image.new("RGB", (cols * cw, rows * ch), "black")
    draw = ImageDraw.Draw(sheet)
    for i, stamp in enumerate(SIDE_BY_SIDE):
        ref = Image.open(os.path.join(ref_dir, f"full_{stamp}.png")).convert("RGB").resize((tw, th))
        ours = Image.open(frames[stamp]).convert("RGB").resize((tw, th))
        x, y = (i % cols) * cw, (i // cols) * ch
        sheet.paste(ref, (x, y))
        sheet.paste(ours, (x + tw + 8, y))
        label(draw, x, y, f"{stamp} reference")
        label(draw, x + tw + 8, y, f"{stamp} rebuild")
    sheet.save(out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", default="demos/muse-rebuild.mp4")
    ap.add_argument("--contact", default="demos/muse-rebuild-contact-sheet.png")
    ap.add_argument("--side", default="demos/muse-side-by-side.png")
    ap.add_argument("--ref", default="")
    args = ap.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        frames = {stamp: extract(args.video, stamp, tmp) for stamp in TIMESTAMPS}
        contact_sheet(frames, args.contact)
        print("wrote", args.contact)
        if args.ref and os.path.isdir(args.ref):
            side_by_side(frames, args.ref, args.side)
            print("wrote", args.side)


if __name__ == "__main__":
    main()
