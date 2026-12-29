# Package index

Blood Motion is a workspace of small packages. `lib/` holds the pure engine, `cli/` holds the
render app, and every effect family lives in its own package under `effects/` with its own
README, tests and example composition.

- **Core engine** — [`lib/`](../lib/) (`blood_motion`): colours, easings and springs, keyframe
  tracks, TrueType text layout, shapes and trim paths, layers, masks, compositing, scene,
  timeline + transitions, audio plan/analysis, media rasters, registry. Pure (`caps: []`).
  Reference: [api.md](api.md).
- **CLI** — [`cli/`](../cli/) (`blood_motion_cli`): `render`, `still`, `audio`, `frames`, `gif`,
  `webm`, `pack`, `preview` (local Studio preview server) and the media frame cache.
- **Vendored font parser** — [`vendor/text-font/`](../vendor/text-font/): patched `pkg/text/font`
  (TrueType `glyf` outlines) used by `lib/text.blood`.

## Effect packages

| Package | README | What's inside |
|---|---|---|
| `effects.backgrounds` | [effects/backgrounds/README.md](../effects/backgrounds/README.md) | 28 animated background & texture generators (dot matrix, aurora, mesh gradient, conic rays, bokeh, starfield, halftone, topo, …) and 6 named palettes, by-name registry. |
| `effects.captions` | [effects/captions/README.md](../effects/captions/README.md) | SRT / WebVTT / plain-text parsing, five burn-in caption styles with karaoke word timings, lower thirds / name straps / chapter titles / ticker tape, social formats with safe zones, and the export pack. |
| `effects.dataviz` | [effects/dataviz/README.md](../effects/dataviz/README.md) | 35 animated builders: bar / line / area / scatter / bubble charts, donut / pie / gauge / radial progress, counters, odometers, heatmaps, tables, funnels, pyramids, stat cards, chart cards. |
| `effects.icons` | [effects/icons/README.md](../effects/icons/README.md) | 81 rounded-stroke UI icons, 32 app-icon marks, squiggle logos, a bobbing mascot, orbiting rings and an SVG path importer — all vector, no assets. |
| `effects.media` | [effects/media/README.md](../effects/media/README.md) | Host-side PNG/JPEG still loading and ffmpeg → deterministic frame cache for mp4 clip layers. |
| `effects.motion` | [effects/motion/README.md](../effects/motion/README.md) | 23 seeded particle systems (confetti, sparkle, fireflies, confetti burst, …), 15 2.5D camera ops (pan, tilt, dolly zoom, handheld, …) and 9 micro-motion helpers (wobble, bezier follow, …). |
| `effects.pixel` | [effects/pixel/README.md](../effects/pixel/README.md) | 45 deterministic pixel effects — blurs, glitch, halftone, duotone, dissolve, bloom, scanlines, mattes — as frame post effects, layer effects or keyframed `PixelTrack`. |
| `effects.sound` | [effects/sound/README.md](../effects/sound/README.md) | 40 procedural sound cues, music generators (beat grid, drum loop, chord pad, arpeggio, mini-track) and a beat-grid importer; stereo 48 kHz, deterministic. |
| `effects.templates` | [effects/templates/README.md](../effects/templates/README.md) | 12 ready-made ad compositions (product launch, app promo, pricing, testimonial, event, sale, stats, onboarding, social story, integration, logo reveal, feature highlight) built from the other packages. |
| `effects.transitions` | [effects/transitions/README.md](../effects/transitions/README.md) | 39 named transitions (shape wipes, page flip, luma wipe, pixel dissolve, whip pan, zoom blur, …) plus 19 reveal helpers and the reference-ad timings. |
| `effects.typeanim` | [effects/typeanim/README.md](../effects/typeanim/README.md) | 32 text animators and builders: elastic / drop-in / swing-in / ripple per-char animators, gradient and outline text, scramble, typewriter, split-flap, terminal, count-up, arc text, word colours, underline reveal, 3D extrude. |
| `effects.uikit` | [effects/uikit/README.md](../effects/uikit/README.md) | 80 UI components across 11 families: cursors and click ripples, buttons and inputs, cards, chat bubbles, browser / phone / laptop frames, toasts, chips, dashboards, and the shared theme tokens. |
| `effects.extras` | [effects/extras/README.md](../effects/extras/README.md) | 70 named layer-level effects filling the catalogue gaps: title stacks, badges, buttons, sheets, charts, comic bursts, zoom preset transitions and more. |
| `effects.extras_fx` | [effects/extras_fx/README.md](../effects/extras_fx/README.md) | 14 pure framebuffer ops (invert hit, bleach bypass, optical/colour grades) that run on a rendered RGBA buffer. |

## Examples index

Each example is a runnable package under [`examples/`](../examples/):

| Example | What it renders |
|---|---|
| [`examples/showreel`](../examples/showreel/main.blood) | The 47 s, 1280×720@60 tour of the toolkit on a 123 BPM beat — [demos/showreel.mp4](../demos/showreel.mp4). |
| [`examples/hello`](../examples/hello/main.blood) | Smallest composition: gradient field, rounded card, per-char title rise. |
| [`examples/kinetic`](../examples/kinetic/main.blood) | Kinetic typography, gradient text, trim-path ring, mask reveal, dip transition. |
| [`examples/promo`](../examples/promo/main.blood) | Three-shot product ad with UI cards, toasts, glow, audio and audio-reactive pulse. |
| [`examples/mediademo`](../examples/mediademo/main.blood) | Graded JPEG hero + scrim, UI card over media, looping mp4 picture-in-picture and cutaways. |
| [`examples/muse`](../examples/muse/main.blood) | Shot-by-shot rebuild of the 34.4 s Meta "Muse" film. |
| [`examples/uikit-gallery`](../examples/uikit-gallery/main.blood) | Labelled contact sheets of every UI kit component + a 5 s animated demo. |
| [`examples/datavizgallery`](../examples/datavizgallery/main.blood) | Contact sheet and showcase MP4 for every data-viz builder. |
| [`examples/icons-kit`](../examples/icons-kit/motion.blood) | Icon / mark contact sheet and a 5 s orbit + mascot demo. |
| [`examples/typeanim`](../examples/typeanim/main.blood) | Two 16-tile contact sheets of every text animator and builder. |
| [`examples/backgrounds_sheet`](../examples/backgrounds_sheet/main.blood) · [`backgrounds_palettes`](../examples/backgrounds_palettes/main.blood) · [`backgrounds_demo`](../examples/backgrounds_demo/main.blood) | Background contact sheet, palette matrix, and a 10 s background cut reel. |
| [`examples/pixelgallery`](../examples/pixelgallery/main.blood) | Contact sheet and showcase MP4 of all 45 pixel effects. |
| [`examples/motiongallery`](../examples/motiongallery/main.blood) | Contact sheet and showcase MP4 of particles, camera ops and micro-motion. |
| [`examples/transitions`](../examples/transitions/main.blood) | Renders any named transition between two labelled shots (CLI-driven). |
| [`examples/templates-gallery`](../examples/templates-gallery/main.blood) | 12-template contact sheet, a 20 s template showreel, or one template at a time. |
| [`examples/captions`](../examples/captions/main.blood) | SRT-captioned demo, caption style sheet, format comparison and titles sheet. |
| [`examples/sound-reel`](../examples/sound-reel/main.blood) | Every named sound cue in sequence as WAV + waveform contact sheet. |

## Docs

- [api.md](api.md) — the engine API (scenes, layers, tracks, text, shapes, masks, timelines, audio, CLI).
- [preview.md](preview.md) — the local Studio preview server.
- [adding-effects.md](adding-effects.md) — how to add an effect, component, animator or transition.
- [CONTRIBUTING.md](CONTRIBUTING.md) — repository layout, conventions, tests, PRs.
- [roadmap.md](roadmap.md) — what shipped and what's next.
- [catalog-coverage.md](catalog-coverage.md) — effect-catalogue coverage audit.
