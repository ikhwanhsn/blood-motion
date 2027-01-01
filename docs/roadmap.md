# Roadmap

Blood Motion grew in three waves (from the toolkit research in BLMO-4). Waves 1 and 2 and the
bulk of Wave 3 have shipped as independent packages under `effects/` (see
[packages.md](packages.md) for the index and [adding-effects.md](adding-effects.md) for how to
add one).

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

## Wave 2 — ad polish (shipped)

| Package | Delivered |
|---|---|
| `effects/pixel` | 45 deterministic pixel effects (blur stack, glitch, halftone, duotone, dissolve, bloom, scanlines, mattes) as post fx, layer fx or keyframed tracks |
| `effects/typeanim` | 32 text animators and builders (elastic, drop-in, swing, ripple, gradient/outline text, scramble, split-flap, terminal, count-up, arc text, 3D extrude) |
| `effects/uikit` | 80 UI components across 11 families (cursors, buttons, inputs, cards, chat, frames, toasts, chips, dashboards) |
| `effects/backgrounds` | 28 animated background generators + 6 named palettes |
| `effects/icons` | 81 UI icons, 32 app marks, squiggle logos, mascot, orbit rings, SVG path importer |
| `effects/transitions` | 39 named transitions + 19 reveal helpers + reference-ad timings |
| `effects/dataviz` | 35 animated data-viz builders and stat/chart cards |
| `effects/sound` | 40 procedural cues, drum loop, chord pad, arpeggio, mini-track, beat-grid importer |
| `effects/captions` | SRT/VTT parsing, 5 caption styles, titles, social formats + export pack (`frames`, `gif`, `webm`, `pack`) |
| `effects/media` | host image loading, mp4 frame cache and still helpers for media layers |
| `effects/motion` | 23 particle systems, 15 2.5D camera ops, 9 micro-motion helpers |
| `effects/templates` | 12 ready-made ad compositions |
| Studio preview | local browser preview server (`blood run … preview`, see [preview.md](preview.md)) |
| Media layers | PNG/JPEG stills and mp4 clips as first-class layers (`lib/media.blood`) |

## Wave 3 — differentiators

Shipped: particle systems, 2.5D camera / parallax, templates, captions and the export pack
(see the packages above), the 34.4 s [Muse rebuild](../examples/muse/README.md), and the
[showreel](../examples/showreel/main.blood).

Still open: true 3D, path morphing and boolean ops, simulation systems, rigging, interactive
runtime, distributed/cloud rendering, motion blur and supersampling, colour management
(HDR/P3/LUT), Lottie import, template marketplace format.

## Known gaps

- **Radial gradients** — the rasteriser only supports linear gradients; paint with layered circles.
- **Clip-path in SVG** — masks are done as separate raster passes, not SVG `clipPath`.
- **CFF/OTF, variable fonts** — the vendored `text.font` handles TrueType `glyf` only; each weight is
  a separate face in the `FontBook`.
- **Text shaping** — Arabic script only (`lib/shape.blood`); other complex scripts and Latin ligatures
  are not shaped.
- **True motion blur / supersampling** — deferred (dot-count limits in the rasteriser).
- **Per-effect animated parameters** — keyframes exist for layer properties; effect parameters are
  static per layer (pixel effects do have `PostFx.PixelTrack` for keyframed strength).
