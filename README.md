# Blood Motion

**Code-driven motion graphics and video ads in [Blood](https://github.com/anomalyco/blood).**
A frame-pure composition engine: a scene is a pure function of the integer frame, rendered on
the CPU to an SVG document, rasterised with `pkg/svg`, finished with pixel-level compositing, and
streamed straight into ffmpeg as H.264 + AAC.

```
blood run examples.promo.main -- render --out out.mp4
```

[![promo frame](demos/promo-frame-2.png)](demos/promo.mp4)

## What it is

- **Frame-pure and deterministic.** `render_frame(scene, fonts, frame)` depends only on the frame.
  Same input, same pixels: previews, stills, parallel chunks and re-renders never disagree.
- **One model, two authoring styles.** Declarative layers + keyframe tracks, or the `Choreo`
  cursor that plays layers one after another.
- **Kinetic typography.** TrueType outlines via `pkg/text/font`, per-character / per-word / per-line
  animators with stagger, kerning and multi-line alignment.
- **Shapes and draw-on.** Rects, rounded rects, circles, ellipses, stars, lines, arbitrary SVG path
  data, and trim paths (`TrimStart` / `TrimEnd` / `TrimOffset`) for draw-on animations.
- **Compositing.** Layer opacity, blend modes, alpha masks (with feather and inversion),
  layer effects (drop shadow, glow, blur) and frame-level post effects (vignette, grain,
  chroma split, glow).
- **Media layers.** PNG/JPEG stills and mp4 clips as first-class layers: x/y/size/scale/rotate/
  opacity tracks, cover/contain/fill fit, rounded-corner masks, colour grades, gradient scrims,
  the full fx stack, and frame-accurate video playback (trim, offset, speed, loop) with a
  deterministic ffmpeg frame cache.
- **Timelines and transitions.** Shots overlap through transitions (fade, dip-to-colour, slide,
  wipe, zoom, blur, flash) — the timeline length is `sum(durations) - sum(overlaps)`.
- **Sound.** A procedural audio plan (bed, risers, impacts, ticks) rendered to WAV and muxed as
  AAC; audio analysis gives per-frame RMS, 8 FFT bands and onsets that drive any track.
- **A CLI that renders video.** `render` (MP4), `still` (PNG), `audio` (WAV), with parallel
  frame workers (`std.tasks.par_map` over a `PoolTasks` pool).
- **Studio preview.** A local browser preview (`preview`) with a timeline scrubber, play/pause,
  storyboard thumbnails, an audio playhead, and a one-click "Render MP4" button. Frames are
  rendered on demand through the frame-pure engine; see [docs/preview.md](docs/preview.md).

## Install

Requirements: Linux x86-64 (Haswell/Zen+), **Blood 0.0.26** (`curl -fsSL https://blood-lang.org/install.sh | sh`),
**clang ≥ 16**, **ffmpeg** with libx264 and AAC.

```sh
export PATH="$HOME/.blood/bin:$PATH"
git clone https://github.com/ikhwanhsn/blood-motion && cd blood-motion
blood check          # type/ownership/capability check of every workspace member
blood test           # 22 tests: engine, renderer, masks, transitions, audio, ffmpeg smoke
```

## Quickstart

```sh
# Render the three demos (H.264/AAC MP4 into demos/)
blood run examples.hello.main   -- render --out demos/hello.mp4
blood run examples.kinetic.main -- render --out demos/kinetic.mp4
blood run examples.promo.main   -- render --out demos/promo.mp4
blood run examples.mediademo.main -- render --out demos/media-demo.mp4

# A single frame as PNG
blood run examples.promo.main -- still --at 3.4 --out frame.png

# Only the soundtrack
blood run examples.promo.main -- audio --out track.wav

# Local Studio preview (timeline scrubber + storyboard + render button) on 127.0.0.1:4321
blood run examples.promo.main -- preview --port 4321 --name "Promo"
```

Flags: `--out <path>`, `--fps <n>`, `--size <WxH>`, `--crf <n>`, `--preset draft|high|master`,
`--workers <n>`, `--from <s>`, `--to <s>`, `--at <s>` (still), `--muted`.

Export pack: `frames` (PNG sequence), `gif` (ffmpeg palette), `webm` (VP9/Opus) and `pack`
(render one scene at 16:9, 1:1, 9:16 and 4:5). Captions (SRT/WebVTT/plain-text parsing, five
burn-in styles, lower thirds, safe zones and format adaptation) live in
[`effects/captions`](effects/captions/README.md).

A composition is a Blood package with a `scene()` / `timeline()` function and a `main` that
hands it to the CLI:

```blood
namespace examples.hello

pub fn scene() -> blood_motion.scene.Scene {
    let sc = blood_motion.scene.scene(1280u64, 720u64, 60u64, 2.0)
    sc.background(blood_motion.color.hex("#eef1ff"))

    let title = blood_motion.layer.text("Blood Motion", 88.0, "bold")
    title.move_to(640.0, 360.0)
    title.fill(blood_motion.color.hex("#1e1b4b"))
    title.set_text_anim(blood_motion.api.anim_rise(0.035, 0.6, 46.0))
    sc.add(title)
    sc
}

pub fn main() needs { std.sys.Stdio, std.sys.Fs, std.sys.Process, std.sys.Clock, std.sys.Env } fails { std.sys.IoError } {
    let fonts = load_fonts()?                      // see examples/hello/main.blood
    let args = std.os.args()
    provide { std.tasks.PoolTasks } { blood_motion_cli.app.run(args, scene(), fonts)? }
}
```

The full API — every type, preset and flag — is in [docs/api.md](docs/api.md).

## Gallery

| Demo | Duration | What it shows |
|---|---|---|
| [`examples/hello`](examples/hello/main.blood) · [hello.mp4](demos/hello.mp4) | 2.0 s · 1280×720@60 | gradient field, rounded card with blurred drop shadow, per-character title rise |
| [`examples/kinetic`](examples/kinetic/main.blood) · [kinetic.mp4](demos/kinetic.mp4) | 4.1 s · 1280×720@60 · AAC | kinetic typography per word and per char, gradient text, trim-path ring, mask-revealed bar, dip-to-white transition |
| [`examples/promo`](examples/promo/main.blood) · [promo.mp4](demos/promo.mp4) | 6.85 s · 1280×720@60 · AAC | three shots, wipe + zoom transitions, UI card with shadow, spring toasts, glow title, audio plan with audio-reactive scale |
| [`examples/mediademo`](examples/mediademo/main.blood) · [media-demo.mp4](demos/media-demo.mp4) | 4.15 s · 1280×720@60 | graded JPEG hero still with gradient scrim, UI card over media, looping mp4 picture-in-picture, full-bleed video cutaway with cropped frame thumbnails |
| [`examples/captions`](examples/captions/main.blood) · [demo.mp4](renders/BLMO-19/demo.mp4) | 5.6 s · 960×540@30 | SRT-driven karaoke captions, five caption-style contact sheet, 16:9→1:1/9:16/4:5 format comparison, lower thirds + ticker tape, PNG/GIF/WebM/MP4-pack export commands |

[![hello](demos/hello-frame.png)](demos/hello.mp4)
[![kinetic 1](demos/kinetic-frame-1.png)](demos/kinetic.mp4)
[![kinetic 2](demos/kinetic-frame-2.png)](demos/kinetic.mp4)
[![promo 1](demos/promo-frame-1.png)](demos/promo.mp4)
[![promo 3](demos/promo-frame-3.png)](demos/promo.mp4)
[![media demo 1](demos/media-frame-1.png)](demos/media-demo.mp4)
[![media demo 2](demos/media-frame-2.png)](demos/media-demo.mp4)

## Repository layout

```
workspace.blood        workspace members: lib, cli, vendor/text-font, examples/**
  lib/                 blood_motion — the pure engine (caps: [], no std.sys)
    color.blood        RGBA, hex, mixing, gradients, paints
    ease.blood         easing presets, springs, name lookup
    track.blood        keyframes, tracks, interpolate, spring baking
    doc.blood          SVG document + number formatting
    text.blood         TrueType layout → glyph outlines (uses vendored text.font)
    shapes.blood       shape primitives → path d, flatten, trim path
    layer.blood        the layer model, mutators, presets, SVG emission
    fx.blood           RGBA compositing, blur, mask, grain, vignette, chroma
    scene.blood        Scene + render_frame
    timeline.blood     shots, overlap-aware transitions, render_frame
    audio.blood        AudioPlan → WAV, WAV analysis, audio-reactive tracks
    api.blood          shorthand helpers, presets, Choreo cursor
    media.blood        image rasters: decode/encode, fit, crop, grade, scrim, clip timing
    media_draw.blood   rasterise image/video layers into a frame pass buffer
    registry.blood     one place listing every named effect/transition/animator
  cli/                 blood_motion_cli — the render app (file IO, ffmpeg, parallel frames)
  effects/media/       effects.media — host image loader, mp4 frame cache, still helpers
  vendor/text-font/    vendored pkg/text/font (TrueType parser; not in the package catalog)
  examples/            runnable compositions (one package per example)
  assets/fonts/        Roboto Black/Bold/Regular (Apache 2.0), used by the demos
  assets/media/        sample still + clip used by the media demo
  demos/               rendered MP4s and frame screenshots
  docs/                api.md, CONTRIBUTING.md, adding-effects.md, roadmap.md
```

## Roadmap

The engine is Wave 1 of a three-wave plan (see [docs/roadmap.md](docs/roadmap.md)):

- **Wave 1 (shipped here):** composition/timeline, layers, keyframes, easings + springs,
  text animators, shapes + trim paths, masks, transitions, audio + reactive drivers, compositing,
  frame-pure render, CLI render, conventions for growth.
- **Wave 2 (next, parallel threads):** effect stack (wind, wave, glitch, halftone, duotone…),
  UI kit (cursor, toast, browser frame, chat bubbles, pricing cards), particles, 2.5D camera,
  data-viz kit, background library, advanced typography, transition packs, captions, Lottie import.
- **Wave 3:** 3D, path morphing / boolean ops, simulation, rigging, interactive runtime,
  cloud rendering, motion blur, colour management, template marketplace.

Wave 2 and 3 additions follow [docs/adding-effects.md](docs/adding-effects.md): one file per
effect, registered in one place, with tests and a render-check.

## License

MIT — see [LICENSE](LICENSE). Bundled fonts: Roboto, Apache License 2.0.
