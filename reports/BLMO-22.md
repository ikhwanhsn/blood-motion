# BLMO-22 — Wave 5 coverage audit vs the effect catalogs

## Outcome

Audited both research catalogues against `main`, wrote the full coverage matrix to
`docs/catalog-coverage.md`, and filled the Easy/Medium gaps with two new pure packages:

- `effects/extras` — 70 layer-level effects across text (9), shape (14), UI (14), motion (12),
  background (7), audio-reactive (7), data-viz (3) and transition presets (4).
- `effects/extras_fx` — 14 pure RGBA framebuffer ops (invert hit, bleach bypass, selective colour,
  heat haze, fisheye, kaleidoscope, TV static, interference bars, twirl, bulge/pinch, CRT
  curvature, echo feedback, colour wipe, ASCII render).

Every effect is one module file, registered by name (`effects.extras.registry` /
`effects.extras_fx.registry`, 84 names total), documented with one-liners in each package README,
and covered by behavioural + render tests (`extras_tests.blood`, `extras_fx_tests.blood`).

### Coverage before / after (BLMO-4 330-item catalogue)

| Status | Before | After |
|---|---|---|
| ✅ Implemented | 140 | 228 (+88) |
| ◐ Partial | 44 | 44 |
| ❌ Missing | 146 | 58 |

After by difficulty: Easy 150 ✅ / 17 ◐ / 5 ❌ (of 172) · Medium 77 ✅ / 23 ◐ / 21 ❌ (of 121) ·
Hard 1 ✅ / 4 ◐ / 32 ❌ (of 37). 84 new named effects closed 88 previously-missing catalogue
entries because a few new effects cover two related items (e.g. matrix rain #22 + #326, plexus
network #176 + #316, god rays #151 + #324).

- **BLMO-2 primitives (98)**: 67 covered · 28 partial · 3 missing.
- **BLMO-2 assets (85)**: 63 covered · 22 partial · 0 missing (uncovered items are
  reference-specific footage/logos kept external; `effects.media` loads them when supplied).
- Aliases (not re-implemented) are listed in `docs/catalog-coverage.md` §4.

### Remaining gaps and why

- Hard items (solvers / path morphing / true 3D): text morph, liquid text, gravity text, shape
  morph, boolean morph, shape shatter, ink bleed, liquid reveal, cube rotate, 3D cube, mesh warp,
  3D ribbon, fire, liquid splash, logo particle assembly, sand dissolve, particle reassemble,
  datamosh, pixel sorting, slit-scan, watercolour edge, spectrogram waterfall, bar race, Sankey,
  isometric 3D bars, fluid sim, caustics — the Wave-1 CPU renderer has no 3D/solver primitives.
- Engine limits: variable-font animation (TrueType `glyf` only), 3D layer/card flips (#14, #100,
  #101, #119, #139, #140; uniform scale + 2D rotation only), map highlight (no map dataset).
- Easy/Medium backlog left for the next pass: letterbox close, tilt-shift, floor reflection,
  paper tear/brush reveals, camera-shutter/grid-flip/paint-swipe/spin transitions, pill morph,
  drag-and-drop, icon bounce/line-to-fill, logo mark morph/build/coin spin, paper cut layers,
  plus Medium BLMO-2 gaps (text collapse, text reflow, card waterfall, icon fan/swarm).

### Artifacts

- `renders/BLMO-22/extras-contact-sheet.png` — labelled 1680×2290 contact sheet of all 84 effects.
- `renders/BLMO-22/extras-showcase.mp4` — 1280×720@30 showcase, 5 shots, 4 extras transitions,
  AAC audio (~9.4 s).
- `examples/extrasgallery` — reproducible sheet + showcase source.

### Verification

`blood check` → clean. `blood test` → 320 listed / 320 passed / 0 failed (includes the 13 new
extras tests). Both new packages are `caps: []` and deterministic (unit + render assertions).

## PR

Branch `wave5/extras-catalog-gaps` → PR on `ikhwanhsn/blood-motion`.

## Needs

None.

## Cost

~1h of single-machine work; no extra machines or paid APIs.

## Lesson

A single "extras" package with distinct modules per effect, plus a companion pure framebuffer
package, lets a coverage wave land 84 effects without touching `lib/` — registry families and a
rendered tile contact sheet make the whole pack easy to verify at a glance.
