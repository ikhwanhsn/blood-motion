#!/usr/bin/env python3
"""Build the labelled contact sheet for examples/grok-launch (demos/grok-launch-contact-sheet.png).

    python3 examples/grok-launch/tools/make_sheet.py \
        --video demos/grok-launch.mp4 \
        --out demos/grok-launch-contact-sheet.png

Frames are extracted with ffmpeg at every beat of the film's shot list. Requires ffmpeg and Pillow.
"""
import argparse
import os
import subprocess
import tempfile
from PIL import Image, ImageDraw

# (timestamp, caption) — 24 labelled moments across the ten shots
MOMENTS = [
    ("00.60", "S01 cold open · pulse"),
    ("02.00", "S01 frontier model line"),
    ("03.20", "S02 December 29, 2026"),
    ("04.40", "S02 highlight swipe"),
    ("05.70", "S03 GROK 4.8 reveal"),
    ("07.60", "S03 wordmark + orbit"),
    ("09.40", "S04 2.5T counter"),
    ("11.00", "S04 trillion parameters"),
    ("13.00", "S05 leaked AA bars"),
    ("14.60", "S05 chart fully drawn"),
    ("17.60", "S06 CursorBench #1 card"),
    ("19.10", "S06 lower cost card"),
    ("21.30", "S07 chat prompt"),
    ("22.20", "S07 streaming answer"),
    ("24.00", "S07 karaoke captions"),
    ("26.00", "S08 three feature cards"),
    ("28.60", "S08 features settled"),
    ("31.00", "S09 CTA headline"),
    ("32.30", "S09 click ripple"),
    ("33.40", "S10 logo end card"),
    ("35.50", "S10 end card tagline"),
    ("37.40", "S10 end card hold"),
    ("38.40", "S10 fade to black"),
    ("39.60", "S10 black"),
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
    draw.rectangle([x, y, x + w, y + 20], fill="black")
    draw.text((x + 4, y + 4), text, fill="white")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", default="demos/grok-launch.mp4")
    ap.add_argument("--out", default="demos/grok-launch-contact-sheet.png")
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--tw", type=int, default=480)
    ap.add_argument("--th", type=int, default=270)
    args = ap.parse_args()
    cols, tw, th = args.cols, args.tw, args.th
    rows = (len(MOMENTS) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th + 46), "#0d0c22")
    draw = ImageDraw.Draw(sheet)
    draw.text((14, 14), "GROK 4.8 — concept launch film · 39.95 s · 1280x720 @ 60 fps · Blood Motion (examples/grok-launch)",
              fill="#f2f3ff")
    with tempfile.TemporaryDirectory() as tmp:
        for i, (stamp, caption) in enumerate(MOMENTS):
            frame = extract(args.video, stamp, tmp)
            im = Image.open(frame).convert("RGB").resize((tw, th))
            x, y = (i % cols) * tw, 46 + (i // cols) * th
            sheet.paste(im, (x, y))
            label(draw, x, y, f"{stamp} s · {caption}")
    sheet.save(args.out)
    print("wrote", args.out, sheet.size)


if __name__ == "__main__":
    main()
