# Roadmap

Blood Motion is built in three waves (from the toolkit research in BLMO-4). Wave 1 is this
repository's foundation; Wave 2 and 3 grow on it as independent packages (see
[adding-effects.md](adding-effects.md)).

## Wave 1 — foundation (shipped)

| Area | Delivered |
|---|---|
| Composition | `Scene`, frame-pure `render_frame(scene, fonts, frame) → RGBA`, `scene_svg` debug doc |
| Timeline | `Timeline` of `Shot`s, overlap-aware transitions, total length = Σ durations − Σ overlaps |
| Layers | rect, round rect, circle, ellipse, star, line, path, text, group; position, scale, rotate, opacity, stroke, trim |
| Keyframes | `Track` of `Key`s with per-segment easing, springs (`spring_track`), colour tracks, `interpolate` |
| Easing | 32 presets (linear, sine/quad/cubic/quart/quint/expo/circ/back/elastic/bounce × in/out/inOut, hold) + 3 spring presets |
| Text | TrueType outlines, kerning, tracking, leading, multi-line alignment, per-char/word/line animators with stagger |
| Shapes | trim-path draw-on, flatten/length helpers |
| Masks & compositing | alpha masks (feathered, invertible), blend modes (normal/add/screen/multiply), shadow/glow/blur layer fx |
| Post | vignette, grain, chroma split, glow |
| Transitions | fade, dip-to-colour, slide/push, wipe, zoom, blur, flash |
| Audio | procedural cue plan (bed, riser, impact, tick) → WAV → AAC; analysis (RMS, 8 bands, onsets); audio-reactive tracks |
| Authoring | `api` helpers, `enter_*`/`exit_*`/`loop_*` presets, text animator presets, `Choreo` cursor |
| Render | CLI `render` (MP4, parallel workers), `still` (PNG), `audio` (WAV), size/fps/crf/range/mute flags |
| Extensibility | module layout, `registry` for names, conventions in CONTRIBUTING.md + adding-effects.md |

## Wave 2 — ad polish (next, parallel threads)

Effect stack (directional blur, noise dissolve, displacement, ripple, pixelate, posterize,
duotone, LUT, inner shadow, exposure flash, glitch, halftone, luma mattes…), advanced typography
(text on path, karaoke captions, split-flap, terminal, 3D text), UI kit (cursor + click, toast,
browser/phone frame, cards, pills, toggles, chat bubbles, metric/pricing cards, CTA), particles,
2.5D camera (parallax, dolly, shake, rack focus), data-viz kit (bars, line, donut, gauge,
count-up), background library (mesh gradient, aurora, dot grid, halftone, topo, bokeh, starfield),
transition and reveal packs, captions/transcript import, Lottie import, motion tokens.

## Wave 3 — differentiators

True 3D, path morphing and boolean ops, simulation systems, rigging, interactive runtime,
distributed/cloud rendering, motion blur and supersampling, colour management (HDR/P3/LUT),
template marketplace format.

## Deliberately deferred from Wave 1

- **Radial gradients** — the rasteriser only supports linear gradients; paint with layered circles.
- **Clip-path in SVG** — masks are done as separate raster passes, not SVG `clipPath`.
- **Text shaping (GSUB/GPOS), CFF/OTF, variable fonts** — the vendored `text.font` handles TrueType
  `glyf` only; each weight is a separate face in the `FontBook`.
- **Video/image layers** — deferred; `image` decoding exists in `pkg/image` and is a Wave-2 task.
- **Studio preview UI** — the engine is frame-pure and ready for one, but no browser/desktop
  preview ships in Wave 1 (`pkg/ui` needs Clang 19+, the CPU renderer is the supported path).
- **True motion blur / supersampling** — deferred (dot-count limits in the rasteriser).
- **Spatial bezier motion paths, per-effect animated parameters** — keyframes exist for layer
  properties only; effect parameters are static per layer in Wave 1.
