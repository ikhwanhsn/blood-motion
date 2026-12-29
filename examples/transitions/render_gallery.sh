#!/bin/sh
# Renders every named transition in effects/transitions between two labelled shots:
# per-transition stills + clips, a concatenated demo MP4 and labelled contact sheets.
# Usage: sh examples/transitions/render_gallery.sh [out-dir]
set -eu
export PATH="$HOME/.blood/bin:$PATH"
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
cd "$ROOT"
OUT=${1:-/tmp/transitions-gallery}
mkdir -p "$OUT/stills" "$OUT/clips"

NAMES="hard-cut blur-dissolve flash-white dip-white dip-black cover-push \
zoom-blur-out zoom-blur-in collapse-to-dot blur-white-dissolve white-bloom luma-wipe \
iris-wipe diamond-wipe stripes-wipe checkerboard-wipe diagonal-wipe barn-doors clock-wipe \
star-wipe box-wipe push-left push-right push-up push-down parallax-push whip-pan \
whip-pan-vertical slide-rotate glitch-dissolve pixel-dissolve curtain curtain-vertical \
page-flip ripple-wipe light-leak-wipe zoom-through spiral gradient-sweep"

: > "$OUT/list.txt"
for n in $NAMES; do
  AT=0.45
  if [ "$n" = "hard-cut" ]; then AT=0.75; fi
  blood run examples.transitions.main -- still --at "$AT" --transition "$n" --out "$OUT/stills/$n.png" >/dev/null
  blood run examples.transitions.main -- render --transition "$n" --out "$OUT/clips/$n.mp4" --muted --crf 26 >/dev/null
  printf "file '%s'\n" "$OUT/clips/$n.mp4" >> "$OUT/list.txt"
done
ffmpeg -y -hide_banner -loglevel error -f concat -safe 0 -i "$OUT/list.txt" -c copy "$OUT/transitions.mp4"
python3 effects/transitions/contact_sheet.py "$OUT/stills" "$OUT" $NAMES
echo "gallery written to $OUT"
