# effects/backgrounds — background & texture library

28 pure, frame-pure background generators so scenes never start from a flat fill. Every
generator is a function `(Params) -> Vec<Layer>` parameterised by canvas size, palette, density,
speed, seed and intensity, and every one animates over time through loopable tracks (pass
`speed: 0` for a still). Ships with 6 named palettes and a by-name registry.

## Quick start

```blood
let p = effects.backgrounds.common.Params {
    w: 1280.0, h: 720.0,
    palette: effects.backgrounds.palettes.by_name("lavender"),
    density: 1.0, speed: 1.0, seed: 3u64, intensity: 1.0
}

// by name — resolves "dot-matrix", "dotMatrix", "DOT_MATRIX"…
let layers = effects.backgrounds.registry.build("dotMatrix", p) ?? Vec.with_capacity<blood_motion.layer.Layer>(0)
for l in layers.view_of() { sc.add(l.clone()) }

// or get a ready scene (background colour set from the palette)
let sc = effects.backgrounds.registry.scene("aurora", 1280.0, 720.0, "midnight", 1.0, 1.0, 7u64, 60u64, 4.0) ?? sc

// or call a generator directly
let bokeh = effects.backgrounds.bokeh.layers(p)
```

`Params` builders: `Params.new()`, `Params.at(w, h)`, `.with_size`, `.with_palette`,
`.with_density`, `.with_speed`, `.with_seed`, `.with_intensity`.

Registry: `registry.names()`, `registry.has(name)`, `registry.build(name, p)`,
`registry.build_named(name, w, h, palette, density, speed, seed, intensity)`,
`registry.scene(name, w, h, palette, density, speed, seed, fps, duration)`,
`registry.palettes()`, `registry.palette_for(name)` (the palette the gallery uses for each).

## Palettes (`effects.backgrounds.palettes`)

Named constants: `LAVENDER` (the Muse reference field), `MIDNIGHT`, `SUNSET`, `PASTEL`, `MONO`,
`NEON`. Each `Palette` has `bg`, `bg2` (wash stops), `ink`, and accents `a`–`d`.
`palettes.by_name("sunset")`, `palettes.names()`, `palettes.accents(p)` also available.
Lowercase accessor functions (`lavender()`, `midnight()`, …) mirror the constants.

## Generators

| # | Name (module) | What it draws |
|---|---|---|
| 1 | `dotMatrix` (`dot_matrix`) | The reference lavender field: gradient wash + corner shade, a grid of varied-size ink dots with gaps and accent specks, slow sway and shimmering dots |
| 2 | `dotGrid` (`dot_grid`) | Regular dot lattice, dot size falling off from the centre, accent dots; drifts diagonally and wraps seamlessly |
| 3 | `blueprintGrid` (`blueprint_grid`) | Minor/major grid lines, crosshair ticks at major intersections, corner crop marks and a glow; drifts one cell and wraps |
| 4 | `grain` (`grain`) | Dense 1–3 px film-grain specks split into three flickering groups plus hairline fibres |
| 5 | `topo` (`topo`) | Nested organic topographic contour loops around two centres, every fourth ring emphasised, softly swaying |
| 6 | `meshGradient` (`mesh_gradient`) | Large soft accent blobs drifting on independent slow orbits over a wash (stacked-disc radial falloff) |
| 7 | `aurora` (`aurora`) | Broad translucent wave ribbons in accent colours with faded ends, drifting out of phase |
| 8 | `conicRays` (`conic_rays`) | Alternating translucent wedges fanning from the centre, rotating through a full turn |
| 9 | `gradientWaves` (`gradient_waves`) | Stacked wave bands rising from the bottom, each filled with a three-colour gradient and sliding sideways |
| 10 | `bokeh` (`bokeh`) | Out-of-focus discs and hollow rings of varied size/brightness drifting on slow orbits |
| 11 | `starfield` (`starfield`) | Dark wash, nebula glow, pin-point stars, four-point sparkles, twinkling subset, slow pan |
| 12 | `lightLeaks` (`light_leaks`) | Diagonal chains of glowing blobs seeping from the corners, breathing in opacity |
| 13 | `halftone` (`halftone`) | Dot lattice whose radius and colour follow a diagonal wave field — a halftone gradient ramp |
| 14 | `hexGrid` (`hex_grid`) | Flat-top hexagonal lattice of outlined cells with scattered gradient-filled accent hexes |
| 15 | `checkerboard` (`checkerboard`) | Two-tone square tiles scrolling and wrapping seamlessly, with a floating glow |
| 16 | `diagonalStripes` (`diagonal_stripes`) | Rotated stripe pattern in two accent tones scrolling across the grain, wrapping seamlessly |
| 17 | `mountains` (`mountains`) | Low-poly faceted mountain ridges with a glowing sun, each ridge parallaxing at its own speed |
| 18 | `skyline` (`skyline`) | Three depth rows of city buildings with lit window grids (some flickering) and a moon glow |
| 19 | `glassPanel` (`glass_panel`) | Frosted rounded glass card over a colour wash: rim highlight, masked sweeping sheen, rear depth panel |
| 20 | `paper` (`paper`) | Warm wash with fibres, speckles, corner shading and a soft light sweep — editorial paper feel |
| 21 | `scanlines` (`scanlines`) | Scrollable CRT scan lines with emphasised rows and a bright scan band sweeping down |
| 22 | `sunburst` (`sunburst`) | Bold alternating wedges fanned from a low pivot around a glowing sun and horizon band |
| 23 | `spiral` (`spiral`) | Multi-arm glowing Archimedean spirals rotating around the frame centre |
| 24 | `confetti` (`confetti`) | Scattered rectangles, discs and strips in accent colours, each bobbing and tumbling |
| 25 | `particleDust` (`particle_dust`) | Fine motes of light drifting upward with soft halos and opacity shimmer |
| 26 | `silk` (`silk`) | Overlapping diagonal gradient ribbons like folded satin, swaying slowly |
| 27 | `auroraGlass` (`aurora_glass`) | Card back: deep gradient face, aurora ribbons and blobs clipped to a rounded card, moving specular sweep, emblem ring and rim |
| 28 | `vignette` (`vignette`) | Clean gradient wash framed by breathing soft corner shading and edge gradients |

## Animation

All motion lives in `blood_motion.track.Track`s built in `common` (`loop_ramp`, `osc`,
`spin_track`); nothing reads a clock, so frames are deterministic functions of the integer frame.
`loop_ramp` snaps back by exactly one pattern period, so periodic patterns (grids, stripes,
checker, scan lines, dots) loop seamlessly. `speed` scales periods (`0` = static). `seed` drives
all layout hashing (`common.hash01`), `density` scales element counts with sane caps.

## Tests

`effects/backgrounds/backgrounds_tests.blood` — 9 tests: palette resolution, registry naming and
loose lookup, every generator builds and renders a non-flat 160×90 frame, determinism +
animation (and still mode when `speed: 0`), seed/palette variation, density scaling, loop-track
wrapping, palette coverage and a dot-matrix render check.

```sh
blood check
blood test effects/backgrounds/
```

## Demos

- `examples/backgrounds_sheet` → `effects/backgrounds/renders/backgrounds-sheet.png`
  (labelled 4×7 contact sheet of all 28 generators).
- `examples/backgrounds_palettes` → `effects/backgrounds/renders/backgrounds-palettes.png`
  (6 palettes × 3 generators).
- `examples/backgrounds_demo` → `effects/backgrounds/renders/backgrounds-demo.mp4`
  (10 s timeline: dotMatrix → meshGradient → aurora → bokeh → auroraGlass with transitions).

```sh
blood run examples.backgrounds_sheet.main -- still --out effects/backgrounds/renders/backgrounds-sheet.png
blood run examples.backgrounds_palettes.main -- still --out effects/backgrounds/renders/backgrounds-palettes.png
blood run examples.backgrounds_demo.main -- render --out effects/backgrounds/renders/backgrounds-demo.mp4
```

## Notes

- Built on the public `blood_motion` API only; package `caps: []`.
- The rasteriser has no radial gradient, so soft glows are stacked translucent discs
  (`common.blob_group`) — keep `rings` moderate for cheap frames.
- A layer with a mask (glassPanel / auroraGlass sheen) is its own raster pass. Masks are in
  frame coordinates, not layer-local coordinates.
