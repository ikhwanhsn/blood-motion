# Blood Motion

**Code-driven motion graphics and video ads, written in [Blood](https://github.com/anomalyco/blood).**

Blood Motion is a frame-pure composition engine for making polished motion-graphics video in code: a
scene is a pure function of the integer frame number, evaluated on the CPU into an SVG document,
rasterised with `pkg/svg`, finished with pixel-level compositing, and streamed straight into ffmpeg as
H.264 + AAC. It is a small, dependency-free toolkit — a pure core engine, a CLI that renders MP4,
PNG, WAV, GIF and WebM, and fourteen effect packages (backgrounds, UI kit, icons, typography, data-viz,
transitions, pixel effects, particles, media layers, sound, captions, full ad templates and an
extras pack) so you can go from an idea to a finished 60 fps ad without leaving Blood.

[![Showreel contact sheet](demos/showreel-contact-sheet.png)](demos/showreel.mp4)

▶ **[Watch the 47-second showreel](demos/showreel.mp4)** · [Package index](docs/packages.md) · [API reference](docs/api.md) · [Contributing](docs/CONTRIBUTING.md)

![Showreel preview](docs/images/showreel-preview.gif)

## Quickstart

Requirements: Linux x86-64 (Haswell/Zen+), **Blood 0.0.26**, **clang ≥ 16**, **ffmpeg** with
libx264 and AAC.

```sh
# 1. install the Blood toolchain (the compiler, stdlib and its package store)
curl -fsSL https://blood-lang.org/install.sh | sh
export PATH="$HOME/.blood/bin:$PATH"

# 2. get the toolkit and prove it works
git clone https://github.com/ikhwanhsn/blood-motion && cd blood-motion
blood check
blood test

# 3. render a video, a still frame, a WAV, or the full showreel
blood run examples.hello.main   -- render --out hello.mp4
blood run examples.hello.main   -- still  --at 0.8 --out frame.png
blood run examples.promo.main   -- audio  --out track.wav
blood run examples.showreel.main -- render --out showreel.mp4
```

A composition is a Blood package with a `scene()` (or `timeline()`) function and a `main` that hands
it to the CLI. The whole look of a scene fits in about twenty lines:

```blood
pub fn scene() -> blood_motion.scene.Scene {
    let sc = blood_motion.scene.scene(1280u64, 720u64, 60u64, 2.0)   // w, h, fps, seconds
    sc.background(blood_motion.color.hex("#eef1ff"))

    let card = blood_motion.layer.round_rect(560.0, 180.0, 44.0)
    card.move_to(640.0, 380.0)
    card.fill(blood_motion.color.WHITE)
    card.add_fx(blood_motion.layer.shadow(0.0, 24.0, 40.0, 0.28))
    card.enter_pop(0.9, blood_motion.ease.BOUNCY)
    sc.add(card)

    let title = blood_motion.layer.text("Hello, Blood Motion", 64.0, "bold")
    title.move_to(640.0, 380.0)
    title.fill(blood_motion.color.hex("#1e1b4b"))
    title.set_text_anim(blood_motion.api.anim_rise(0.03, 0.5, 36.0))   // per-char rise
    title.start_at(0.15)
    sc.add(title)
    sc
}
```

Copy [`examples/hello/`](examples/hello/main.blood) as a starting point (it holds the same scene plus
the 20-line `main` boilerplate and `package.blood`), then `blood run examples.hello.main -- render`.
Timeline compositions use `timeline()` + `blood_motion_cli.app.run_timeline` — see
[`examples/promo/`](examples/promo/main.blood).

Flags: `--out <path>`, `--fps <n>`, `--size <WxH>`, `--crf <n>`, `--preset draft|high|master`,
`--workers <n>`, `--from <s>`, `--to <s>`, `--at <s>` (still), `--muted`. Export modes: `render`
(MP4), `still` (PNG), `audio` (WAV), `frames` (PNG sequence), `gif`, `webm` (VP9/Opus), `pack`
(one scene at 16:9, 1:1, 9:16 and 4:5) and `preview` (local Studio preview server — see
[docs/preview.md](docs/preview.md)).

## What's in the box

| Package | README | What's inside |
|---|---|---|
| `effects.backgrounds` | [README](effects/backgrounds/README.md) | 28 animated background & texture generators (dot matrix, aurora, mesh gradient, conic rays, bokeh, starfield, halftone, topo, …) + 6 named palettes. |
| `effects.uikit` | [README](effects/uikit/README.md) | 80 UI components across 11 families: cursors, buttons, inputs, cards, chat bubbles, browser / phone / laptop frames, toasts, chips, dashboards, shared theme tokens. |
| `effects.icons` | [README](effects/icons/README.md) | 81 rounded-stroke UI icons, 32 app-icon marks, gradient squiggle logos, an animated mascot, orbit rings and an SVG path importer. |
| `effects.typeanim` | [README](effects/typeanim/README.md) | 32 text animators and builders: elastic / drop-in / swing / ripple, gradient and outline text, scramble, typewriter, split-flap, terminal, count-up, arc text, 3D extrude. |
| `effects.dataviz` | [README](effects/dataviz/README.md) | 35 animated builders: bar / line / area / scatter / bubble charts, donut / pie / gauge / radial progress, counters, heatmaps, tables, funnels, pyramids, stat cards. |
| `effects.transitions` | [README](effects/transitions/README.md) | 39 named transitions (shape wipes, page flip, luma wipe, pixel dissolve, whip pan, zoom blur, …) + 19 reveal helpers and the reference-ad timings. |
| `effects.pixel` | [README](effects/pixel/README.md) | 45 deterministic pixel effects — blurs, glitch, halftone, duotone, dissolve, bloom, scanlines, mattes — as post fx, layer fx or keyframed `PixelTrack`. |
| `effects.motion` | [README](effects/motion/README.md) | 23 seeded particle systems, 15 2.5D camera ops (pan, tilt, dolly zoom, handheld, …) and 9 micro-motion helpers. |
| `effects.media` | [README](effects/media/README.md) | PNG/JPEG still loading and ffmpeg → deterministic frame cache for mp4 clip layers; grading, scrims, crops and rounded-corner masks. |
| `effects.sound` | [README](effects/sound/README.md) | 40 procedural sound cues, music generators (beat grid, drum loop, chord pad, arpeggio, mini-track) and a beat-grid importer. |
| `effects.captions` | [README](effects/captions/README.md) | SRT / WebVTT / plain-text parsing, five burn-in caption styles with karaoke word timings, lower thirds, name straps, chapter titles, ticker tape, social formats with safe zones. |
| `effects.templates` | [README](effects/templates/README.md) | 12 complete ad compositions (product launch, app promo, pricing, testimonial, event, sale, stats, onboarding, social story, integration, logo reveal, feature highlight). |
| `effects.extras` | [README](effects/extras/README.md) | 70 extra layer-level effects filling the catalogue gaps: title stacks, badge pops, bottom sheets, candlesticks, comic bursts, zoom presets and more. |
| `effects.extras_fx` | [README](effects/extras_fx/README.md) | 14 pure framebuffer ops (invert hit, bleach bypass, optical grades) that run on a rendered RGBA buffer. |

The pure engine itself (`lib/blood_motion`) covers colours and paint, 32 easings + springs, keyframe
tracks, TrueType text layout, shapes and trim paths, layers, masks and blend modes, layer and post
effects, timelines, audio plans with analysis-driven reactive tracks, media rasters and the
`Choreo` cursor — every type, preset and flag is documented in [docs/api.md](docs/api.md). The full
package list with links lives in [docs/packages.md](docs/packages.md).

## Gallery

Every frame below is a real render committed to this repository.

| | |
|---|---|
| ![showreel frame](docs/images/showreel-intro.png) **Title card** — dot-matrix background + per-char rise | ![showreel frame](docs/images/showreel-uikit.png) **UI kit** — browser window, toast, CTA, cursor click |
| ![showreel frame](docs/images/showreel-icons.png) **Icons & orbit** — mascot hub ringed by 32 app marks | ![showreel frame](docs/images/showreel-dataviz.png) **Data-viz** — bar chart and multi-line chart cards |
| ![showreel frame](docs/images/showreel-particles.png) **Particles** — confetti, sparkles and fireflies | ![showreel frame](docs/images/showreel-media.png) **Media layers** — graded still + mp4 picture-in-picture |
| ![showreel frame](docs/images/showreel-captions.png) **Captions** — SRT karaoke captions on a title card | ![showreel frame](docs/images/showreel-outro.png) **Logo end card** — squiggle mark + wordmark |

More renders: [demos/showreel.mp4](demos/showreel.mp4) (47 s) ·
[demos/showreel-contact-sheet.png](demos/showreel-contact-sheet.png) (all 31 shots) ·
[demos/muse-rebuild.mp4](demos/muse-rebuild.mp4) (the 34.4 s Muse ad rebuilt shot by shot) ·
[demos/transitions.mp4](demos/transitions.mp4) ·
[demos/templates showreel](renders/BLMO-18/templates-showreel.mp4) ·
[demos/pixel-showcase.mp4](demos/pixel-showcase.mp4) ·
[demos/motion-showcase.mp4](demos/motion-showcase.mp4) ·
[sound reel](demos/sound-reel.mp4) ·
contact sheets: [templates](renders/BLMO-18/templates-sheet.png),
[typeanim](renders/typeanim/sheet-a.png),
[pixel](demos/pixel-effects-contact-sheet.png),
[motion](demos/motion-effects-contact-sheet.png),
[captions](renders/BLMO-19/styles.png),
[transitions](demos/transitions-contact-1.png).

## Examples

| Example | What it renders | Duration |
|---|---|---|
| [`examples/showreel`](examples/showreel/main.blood) | The toolkit tour on a 123 BPM beat: 31 shots across type, UI, backgrounds, icons, data-viz, transitions, pixel, particles, camera, media, templates, captions, end card | 47.2 s · 1280×720@60 |
| [`examples/muse`](examples/muse/main.blood) | Shot-by-shot rebuild of the 34.4 s Meta "Muse" product film (23 shots, reference cuts and transitions) | 34.4 s · 1280×720@60 |
| [`examples/hello`](examples/hello/main.blood) | The smallest composition: gradient field, rounded card with shadow, per-char title rise | 2.0 s · 1280×720@60 |
| [`examples/kinetic`](examples/kinetic/main.blood) | Kinetic typography, gradient text, trim-path ring, mask-revealed bar, dip-to-white transition | 4.1 s · 1280×720@60 |
| [`examples/arabic`](examples/arabic/main.blood) | Arabic title, vowelled line and a mixed Arabic/Latin line arriving word by word | 5.0 s · 1280×720@30 |
| [`examples/promo`](examples/promo/main.blood) | Three-shot product ad: wipe + zoom transitions, UI card, spring toasts, glow title, audio + reactive scale | 6.85 s · 1280×720@60 |
| [`examples/mediademo`](examples/mediademo/main.blood) | Graded JPEG hero with scrim, UI card over media, looping mp4 picture-in-picture, video cutaway | 4.15 s · 1280×720@60 |
| [`examples/templates-gallery`](examples/templates-gallery/main.blood) | 12-template contact sheet, 20 s showreel, or a single template | 20.1 s · 1280×720@30 |
| [`examples/uikit-gallery`](examples/uikit-gallery/main.blood) | Four labelled contact sheets of every UI component + an animated demo | 5 s demo |
| [`examples/datavizgallery`](examples/datavizgallery/main.blood) | Contact sheet and showcase MP4 for all 35 data-viz builders | 7 s showcase |
| [`examples/icons-kit`](examples/icons-kit/motion.blood) | Icon / mark contact sheet and an orbit + mascot demo | 5 s demo |
| [`examples/typeanim`](examples/typeanim/main.blood) | Two 16-tile contact sheets covering every text animator and builder | stills |
| [`examples/backgrounds_sheet`](examples/backgrounds_sheet/main.blood) · [`backgrounds_palettes`](examples/backgrounds_palettes/main.blood) · [`backgrounds_demo`](examples/backgrounds_demo/main.blood) | Background contact sheet, palette matrix and a background cut reel | 10 s reel |
| [`examples/pixelgallery`](examples/pixelgallery/main.blood) | Contact sheet and showcase MP4 of all 45 pixel effects | 5 s showcase |
| [`examples/motiongallery`](examples/motiongallery/main.blood) | Contact sheet and showcase MP4 of particles, camera ops and micro-motion | 6 s showcase |
| [`examples/transitions`](examples/transitions/main.blood) | Renders any named transition between two labelled shots (`--transition zoom-blur-out`) | CLI-driven |
| [`examples/captions`](examples/captions/main.blood) | SRT-captioned demo, caption style sheet, format comparison, titles sheet | 5.6 s · 960×540@30 |
| [`examples/sound-reel`](examples/sound-reel/main.blood) | Every named sound cue in sequence as WAV + waveform contact sheet | — |

More detail and per-example commands are in [docs/packages.md](docs/packages.md#examples-index).

## How it works

```
FontBook  ──┐
Scene     ──┼─► render_frame(scene, fonts, frame) ─► RGBA frame ─► ffmpeg ─► H.264 + AAC
Timeline  ──┘   (shots + overlap-aware transitions)
```

- **Frame-pure and deterministic.** `render_frame(scene, fonts, frame)` depends only on the frame
  number. Same input, same pixels: previews, stills, parallel chunks and re-renders never disagree.
- **One model, two authoring styles.** Declarative layers + keyframe tracks, or the `Choreo` cursor
  that plays layers one after another.
- **Compose, don't paint.** Layers are rects, rounded rects, circles, ellipses, stars, lines, paths
  (trim-path draw-on), text with per-char / word / line animators, images, videos and groups — with
  opacity, blend modes, alpha masks, shadows, glows, blur and pixel effects.
- **Timelines.** Shots overlap through transitions; total length is `sum(durations) - sum(overlaps)`.
- **Audio.** A procedural `AudioPlan` (bed, risers, impacts, ticks) or a mastered `effects.sound`
  track is rendered to WAV and muxed as AAC; analysis gives per-frame RMS, 8 FFT bands and onsets
  that can drive any track.

## Repository layout

```
workspace.blood        workspace members: lib, cli, vendor/text-font, examples/**, effects/**
  lib/                 blood_motion — the pure engine (caps: [], no std.sys)
  cli/                 blood_motion_cli — render app: args, ffmpeg, parallel frames, stills
  effects/             fourteen effect packages, each with its own README and tests
  examples/            runnable compositions (one package per example)
  assets/              Roboto + Lato fonts (Apache 2.0 / OFL) and the sample still + clip used by the demos
  demos/               rendered MP4s, frame stills and contact sheets
  docs/                api.md, packages.md, preview.md, CONTRIBUTING.md, adding-effects.md, roadmap.md
  vendor/text-font/    vendored pkg/text/font (TrueType outlines; not in the package catalog)
```

## Docs

- [docs/api.md](docs/api.md) — the engine API: scenes, colours, layers, keyframes, easing, text,
  shapes, masks, timelines, audio, choreography, registry, CLI, media layers, gotchas.
- [docs/packages.md](docs/packages.md) — every package with a one-line description and its README.
- [docs/preview.md](docs/preview.md) — the local Studio preview server.
- [docs/adding-effects.md](docs/adding-effects.md) — add an effect, component, animator or transition.
- [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md) — conventions, tests, rendered demos, pull requests.
- [docs/roadmap.md](docs/roadmap.md) — what shipped and what's next.
- [docs/catalog-coverage.md](docs/catalog-coverage.md) — the effect-catalogue coverage audit.

## Contributing

Contributions are welcome — new effects, components, animators, templates, examples, docs or bug
fixes. Start with [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md) and
[docs/adding-effects.md](docs/adding-effects.md): one file per contribution, a sibling test, a
render-check, `blood check` + `blood test` green, and a PR against `main`. Everything must stay
deterministic and frame-pure.

## Who makes this

Blood Motion is built and maintained by [Ikhwanul Husna](https://github.com/ikhwanhsn) as an
open-source toolkit for [Blood](https://github.com/anomalyco/blood), a new systems language. It
started as a shot-by-shot rebuild of a product film and grew into a reusable motion-graphics stack —
the goal is simple: make it easy for anyone to write a video that looks like it came from a studio.
Issues, ideas and pull requests are welcome.

## License

MIT — see [LICENSE](LICENSE). Bundled fonts: Roboto (Apache 2.0) and Lato (SIL Open Font License).
