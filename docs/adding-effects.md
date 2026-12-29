# Adding an effect, component, text animator or transition

This is the step-by-step recipe for the expansion waves. Follow it exactly — the conventions are
what let many threads land work in parallel without colliding.

## 0. The golden rules

1. **One concept per file**, its own `<name>.blood`, with a sibling `<name>_tests.blood`.
2. **Your own package** (`effects/<group>/`, `ui/<group>/`, …) for anything beyond a core builtin.
   The only shared files you touch are `workspace.blood` (one member line) and — for pixel effects
   only — three additive lines in the core (enumerated below).
3. **Build on the public API** (`blood_motion.*`): layers, tracks, `TextAnim`, `Paint`, `defs`,
   `fx` pixel helpers. Do not re-implement what `lib/` already does.
4. **Pure.** Your package is `caps: []`. If you need a file or a process, it belongs in an example.
5. **Prove it.** Behaviour test + render check + a still for the PR.

## 1. A text animator (no core edits)

A text animator is a `blood_motion.layer.TextAnim`: per-unit tracks (`x`, `y`, `scale`, `rotate`,
`opacity`) evaluated at `local_time - unit_index * stagger`.

`effects/typography/scramble.blood`:

```blood
namespace effects.typography.scramble

/// Characters drop in from above with a spin, one after another.
pub fn scramble(stagger: f32, drop: f32) -> blood_motion.layer.TextAnim {
    blood_motion.layer.TextAnim {
        unit: .Char,
        stagger,
        x: .None,
        y: .Some(blood_motion.track.Track.of([
            blood_motion.track.ke(0.0, -drop, blood_motion.ease.OUT_EXPO),
            blood_motion.track.k(0.5, 0.0),
        ])),
        scale: .None,
        rotate: .Some(blood_motion.track.Track.of([
            blood_motion.track.ke(0.0, -25.0, blood_motion.ease.OUT_BACK),
            blood_motion.track.k(0.55, 0.0),
        ])),
        opacity: .Some(blood_motion.track.Track.of([
            blood_motion.track.k(0.0, 0.0),
            blood_motion.track.k(0.15, 1.0),
        ])),
    }
}
```

Test — `effects/typography/scramble_tests.blood`:

```blood
namespace effects.typography.scramble_tests

test "scramble units start above, rotated and invisible" {
    let ta = effects.typography.scramble.scramble(0.03, 40.0)
    assert ta.unit is .Char
    let y = ta.y ?? blood_motion.track.still(0.0)
    assert y.sample(0.0) < -30.0
    assert y.sample(1.0) > -1.0 && y.sample(1.0) < 1.0
}
```

Use it from an example (after adding the dependency to the example's `package.blood`):

```blood
title.set_text_anim(effects.typography.scramble.scramble(0.03, 40.0))
```

Register the name in **your package's** `names()` list (not the core registry):

```blood
// effects/typography/registry.blood
namespace effects.typography.registry
pub fn names() -> Vec<str> { ["scramble"] }
```

## 2. An entrance / exit preset

Return a `Track` built from the layer's base value, or write a `Layer` dot-method. Dot-methods
must be declared in `lib/layer.blood` (Blood resolves them in the type's own namespace), so for
wave work prefer plain functions that take the base value:

```blood
/// Slide in from the right, with a slight rotation settle.
pub fn enter_swing_x(base_x: f32, dx: f32, dur: f32) -> blood_motion.track.Track {
    blood_motion.track.Track.of([
        blood_motion.track.ke(0.0, base_x + dx, blood_motion.ease.OUT_EXPO),
        blood_motion.track.k(dur, base_x),
    ])
}

// usage
card.animate(.X, effects.motion.enter_swing_x(card.x, 140.0, 0.7))
```

## 3. A UI component

Return one or more layers positioned around the origin; the caller moves them, wraps them in
`blood_motion.layer.group(...)`, or animates them.

```blood
namespace ui.pills

/// A rounded pill with centred label text. Returns the background and the label layers.
pub fn pill(label: str, w: f32, h: f32, bg: blood_motion.color.Paint, fg: blood_motion.color.Rgba, font: str) -> Vec<blood_motion.layer.Layer> {
    let out: Vec<blood_motion.layer.Layer> = Vec.with_capacity<blood_motion.layer.Layer>(2)
    let bg_layer = blood_motion.layer.round_rect(w, h, h * 0.5)
    bg_layer.fill_paint(bg)
    let txt = blood_motion.layer.text(label, h * 0.42, font)
    txt.fill(fg)
    out.push(bg_layer)
    out.push(txt)
    out
}
```

Component files live in `ui/<group>/`, one component per file, with tests that check geometry
(positions, sizes, layer count) — and at least one render check for the whole group.

## 4. A transition

Transitions are `blood_motion.timeline.Transition`, which wrap a `Kind`, a duration and an ease.
New *presets* use the existing kinds (no core edit):

```blood
namespace effects.transitions

/// A crisp left-to-right wipe with a 2% soft edge.
pub fn curtain(duration: f32) -> blood_motion.timeline.Transition {
    blood_motion.timeline.wipe(duration, 0.0, 0.02)
}
```

A brand-new *kind* (e.g. "shutter", "glass") is a small additive core edit in
`lib/timeline.blood`:

1. add a variant to `Kind` (e.g. `Shutter { blades: u64 }`);
2. add an arm to `blend_shot(a, b, kind, p, w, h)` that returns the blended buffer;
3. add the builder `pub fn shutter(duration: f32, blades: u64) -> Transition`;
4. register the name in `lib/registry.blood` (`transitions()` + `transition_by_name`);
5. add tests in `lib/core_tests.blood`-style (a pixel assertion on a 160×90 timeline).

Keep that PR to the transition only so reviewers can see the enum grow by one arm.

## 5. A frame-level post effect (pixel effect)

Pixel effects operate on a straight-alpha RGBA8 buffer `w * h * 4` and return a new buffer.

Step 1 — the pixel function in `lib/fx.blood` (same file, one function block, e.g.):

```blood
/// Halftone: turns luminance into a dot grid. `cell` is the dot spacing in pixels.
pub fn halftone(src: Vec<u8>, w: u64, h: u64, cell: f32) -> Vec<u8> {
    let out = src.clone()
    let c = std.num.max(2.0, cell)
    let y: u64 = 0u64
    while y < h {
        let x: u64 = 0u64
        while x < w {
            let o = (y * w + x) * 4u64
            let lum = (src[o].to_f32() * 0.2126 + src[o + 1u64].to_f32() * 0.7152 + src[o + 2u64].to_f32() * 0.0722) / 255.0
            // distance to the nearest cell centre, in cell units
            let dx = (x.to_f32() % c) / c - 0.5
            let dy = (y.to_f32() % c) / c - 0.5
            let inside = if (dx * dx + dy * dy) <= (lum * 0.25) { 255u8 } else { 0u8 }
            let _ = (dx, dy)
            out[o] = inside; out[o + 1u64] = inside; out[o + 2u64] = inside
            x += 1u64
        }
        y += 1u64
    }
    out
}
```

Step 2 — a `PostFx` variant in `lib/scene.blood` and its render arm:

```blood
pub enum PostFx {
    Vignette(f32)
    Grain(f32)
    Chroma(f32)
    Glow { radius: f32, intensity: f32 }
    Halftone(f32)                       // ← new
}

// in render_frame's `for p in sc.fx.view_of()` match:
.Halftone(cell) => { frame_buf = blood_motion.fx.halftone(frame_buf.clone(), w, h, cell) }
```

Step 3 — register in `lib/registry.blood`: add `"halftone"` to `effects()`, and an arm in
`post_by_name`:

```blood
"halftone" => .Some(blood_motion.scene.PostFx.Halftone(param))
```

Step 4 — tests. Pixel-level unit test on a tiny buffer in `lib/core_tests.blood` (or your
package's test importing `blood_motion`), plus a render check:

```blood
test "halftone quantises luminance into cells" {
    let src = Vec.filled(8u64 * 8u64 * 4u64, 200u8)
    let out = blood_motion.fx.halftone(src, 8u64, 8u64, 4.0)
    assert out.len() == src.len()
    assert out[3u64] == 255u8
}
```

Step 5 — example usage:

```blood
sc.post(blood_motion.scene.PostFx.Halftone(6.0))
```

A **layer-level pixel effect** (e.g. a per-layer glitch) follows the same shape: a pixel helper
in `fx.blood`, an `Fx` variant in `lib/layer.blood`, and an arm in `scene.draw_pass`. Because a
layer with any `Fx` becomes its own raster pass, your helper receives that layer's RGBA buffer.

## 6. An example scene

```
examples/<name>/
  package.blood   Package { name: "examples.<name>", deps: [Dep { name: "blood_motion" },
                  Dep { name: "blood_motion_cli", caps: [.Fs, .Process, .Stdio, .Clock, .Env, .Scheduler] },
                  Dep { name: "<wave package>" }], caps: [.Fs, .Process, .Stdio, .Clock, .Env, .Scheduler] }
  main.blood      namespace examples.<name>  (so `blood run examples.<name>.main` resolves)
```

Depend on the wave package you want to show off; every example must render in under ~30 s at
1280×720@60 and be at most ~10 s long. Add its screenshot to `demos/` and a row to the README
gallery.

## 7. Checklist before opening the PR

- [ ] `<name>.blood` in its own package, one concept, doc comment at the top.
- [ ] `<name>_tests.blood` with a behavioural assertion (values, not screenshots).
- [ ] A render-check: 160×90 frame rendered and key pixels asserted (see `cli/app_tests.blood`).
- [ ] Registered: core builtin → `lib/registry.blood`; wave package → your `names()` list.
- [ ] Used by an example (new or existing) and rendered once at 1280×720 for the PR still.
- [ ] `blood check && blood test` green from the repo root.
- [ ] No host access in the wave package (`caps: []`), no wall-clock, no unseeded randomness.
- [ ] If you touched a shared enum, say so in the PR description.
