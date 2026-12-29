#!/usr/bin/env python3
"""Build demos/showreel-contact-sheet.png from demos/showreel.mp4.

Extracts one frame per showreel shot with ffmpeg and composes a labelled 4-column sheet
with Pillow. Usage (from the repo root):

    python3 examples/showreel/contact_sheet.py demos/showreel.mp4 demos/showreel-contact-sheet.png
"""
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

# (timestamp in seconds, shot label) — midpoints of every shot in examples/showreel.
SHOTS = [
    (0.98, "01  title / dotMatrix"),
    (3.19, "02  kinetic typography"),
    (5.90, "03  text builders"),
    (7.63, "04  backgrounds: aurora"),
    (8.43, "05  backgrounds: meshGradient"),
    (9.22, "06  backgrounds: conicRays"),
    (10.02, "07  backgrounds: bokeh"),
    (10.80, "08  backgrounds: starfield"),
    (12.53, "09  UI kit: browser + toast + cursor"),
    (15.21, "10  UI kit: chat + phone + metric card"),
    (17.92, "11  icons & orbit"),
    (20.61, "12  data-viz: bars + line"),
    (23.31, "13  data-viz: donut + gauge + stat"),
    (25.04, "14  transition: iris-wipe"),
    (25.78, "15  transition: zoom-blur-out"),
    (26.52, "16  transition: glitch-dissolve"),
    (27.25, "17  transition: pixel-dissolve"),
    (28.03, "18  transition: whip-pan"),
    (28.80, "19  transition: slide-rotate"),
    (29.56, "20  pixel: halftone"),
    (30.33, "21  pixel: glitch"),
    (31.11, "22  pixel: 8-bit"),
    (32.84, "23  particles"),
    (35.55, "24  2.5D camera"),
    (38.25, "25  media layers"),
    (39.97, "26  template: product-launch"),
    (40.74, "27  template: pricing"),
    (41.52, "28  template: event"),
    (42.29, "29  template: stats"),
    (43.30, "30  captions"),
    (45.74, "31  logo end card"),
]

COLS = 4
TW, TH = 480, 270
STRIP = 30
HEADER = 86


def grab(path: str, t: float, out: str) -> None:
    subprocess.run(
        ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
         "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1", out],
        check=True,
    )


def main() -> None:
    src = sys.argv[1] if len(sys.argv) > 1 else "demos/showreel.mp4"
    dst = sys.argv[2] if len(sys.argv) > 2 else "demos/showreel-contact-sheet.png"
    rows = (len(SHOTS) + COLS - 1) // COLS
    W = COLS * TW
    H = HEADER + rows * (TH + STRIP)
    sheet = Image.new("RGB", (W, H), "#0f1222")
    d = ImageDraw.Draw(sheet)
    try:
        f_head = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
        f_sub = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
        f_lab = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
    except OSError:
        f_head = f_sub = f_lab = ImageFont.load_default()
    d.text((28, 16), "Blood Motion — showreel contact sheet (47 s, 1280×720 @ 60 fps, 123 BPM)", fill="#f4f5ff", font=f_head)
    d.text((28, 52), "31 shots: kinetic type · UI kit · backgrounds · icons/orbit · data-viz · transitions · pixel · particles · 2.5D camera · media · templates · captions",
           fill="#8f95b8", font=f_sub)

    with tempfile.TemporaryDirectory() as tmp:
        for i, (t, label) in enumerate(SHOTS):
            frame = os.path.join(tmp, f"f{i:02d}.png")
            grab(src, t, frame)
            img = Image.open(frame).convert("RGB").resize((TW, TH), Image.LANCZOS)
            col = i % COLS
            row = i // COLS
            x = col * TW
            y = HEADER + row * (TH + STRIP)
            sheet.paste(img, (x, y))
            d.rectangle([x, y + TH, x + TW - 1, y + TH + STRIP], fill="#171a2e")
            d.text((x + 10, y + TH + 7), f"{t:05.2f}s  {label}", fill="#d7dcff", font=f_lab)

    sheet.save(dst)
    print(f"wrote {dst} ({W}x{H}, {len(SHOTS)} shots)")


if __name__ == "__main__":
    main()
