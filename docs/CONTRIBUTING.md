# Contributing to Blood Motion

This repository grows in **waves**: Wave 1 (this repo's foundation) provides the engine; Wave 2
and later add effects, components, text animators, transitions and example scenes as parallel,
independent contributions. This document is the contract that keeps ten threads from colliding.

## Ground rules

- **Language:** Blood 0.0.26. Read the syntax cheatsheet if you are new to it
  (`docs/` references the idioms used here): `let` is mutable, no `let mut`, no `str +`, no `as`,
  mutating call sites write `mut x` / `move x`, functions that touch the host declare `needs { ... }`
  and `fails { ... }`, `?` propagates, `??` supplies a default.
- **The core stays pure.** `lib/` (`blood_motion`) has `caps: []` and must never reference
  `std.sys`. File IO, ffmpeg and `std.os.args` live only in `cli/` (`blood_motion_cli`) and in
  example packages. This keeps `blood build --target wasm32-wasip1` viable for the engine.
- **Frame-pure.** Everything the engine evaluates is a function of the integer frame. No
  wall-clock, no unseeded randomness, no mutable globals. Seeded randomness is fine (see
  `std.rand.seeded`).
- **One file per contribution.** Each effect / component / animator / transition lives in its own
  `<name>.blood` with a sibling `<name>_tests.blood`. Never grow an existing file with someone
  else's effect.
- **Additive, not invasive.** Do not change public signatures or existing behaviour. If the
  engine lacks a primitive, add a new function instead of generalising an old one.

## Repository layout

```
workspace.blood      # members: ["lib", "cli", "vendor/text-font", "examples/**", "effects/**"]
lib/                 # blood_motion  — the engine (color, ease, track, doc, text, shapes,
                     #   layer, fx, scene, timeline, audio, api, media, registry)
cli/                 # blood_motion_cli — render app: args, ffmpeg, parallel frames, stills
effects/<group>/     # effect packages, each with package.blood, README.md and tests
vendor/text-font/    # vendored pkg/text/font (TrueType parser; not in the package catalog)
examples/<name>/     # one package per example composition: package.blood + main.blood
assets/fonts/        # Roboto Black/Bold/Regular for the demos
demos/               # rendered MP4s + frame screenshots referenced by the README
docs/                # api.md, packages.md, preview.md, CONTRIBUTING.md, adding-effects.md, roadmap.md
```

## The engine at a glance (what you build on)

```
lib/color.blood     Rgba, hex, mix, Linear/Stop, Paint, Defs
lib/ease.blood      Ease presets, apply, by_name, Spring + constants
lib/track.blood     Key, Track.of / sample, spring_track, ColorTrack, interpolate
lib/doc.blood       number formatting, SVG document, rect_path, ellipse_path
lib/text.blood      layout_line / layout_block → Glyph outlines + positions
lib/shape.blood     Arabic shaping (GSUB/GPOS joining, marks) and bidirectional line order
lib/shapes.blood    Shape → path d, flatten, trim, path_length
lib/layer.blood     Layer, Kind, Prop, Anim, TextAnim, Fx, Mask, FontBook, emit
lib/fx.blood        composite_into, blurred, shifted, tinted, vignette, grain, chroma_split, zoom_buf
lib/scene.blood     Scene, PostFx, render_frame
lib/timeline.blood  Timeline, Shot, Transition + 7 kinds, render_frame
lib/audio.blood     AudioPlan + cues, plan_wav, analyze, reactive_* tracks
lib/api.blood       shorthand, enter_*/exit_*/loop_* helpers, text animator presets, Choreo
lib/registry.blood  the single list of names + by-name resolvers
```

Read [api.md](api.md) before writing anything; it is the public surface and is kept current.

## Adding an effect, component, text animator or transition

The detailed checklist is in [adding-effects.md](adding-effects.md). The short version:

1. **Create your file** in the right package (see below), one concept per file, `pub` API, a
   doc comment at the top explaining the visual behaviour in one or two sentences.
2. **Add a sibling `<name>_tests.blood`** with at least one behavioural test (values, not
   snapshots) and one render-check.
3. **Register the name** — if it is a core builtin, add it to `lib/registry.blood`; wave packages
   export their own `names()` list instead (see below).
4. **Prove it renders** — a render-check is a tiny `main` (or test) that builds a 160×90 scene,
   renders one frame and asserts the output is what you expect; then render a 1280×720 still for
   the PR so a reviewer can see it.
5. **Reference it from an example** (or add a new `examples/<name>` package) so the feature is
   exercised end to end.

### Where wave packages live

A wave contribution is a **new workspace member package**, so concurrent threads never edit the
same files:

```
effects/<group>/            e.g. effects/glitch, effects/halftone, ui/cards, text/karaoke
  package.blood             Package { name: "effects.<group>", deps: [Dep { name: "blood_motion" }] }
  <name>.blood              namespace effects.<group>.<name>
  <name>_tests.blood        behavioural + render checks
  README.md               what is in the group, one line per effect
```

Add `"effects/**"` (or your top-level folder) to `members` in `workspace.blood` — that is the one
shared line a package needs. Packages must have `caps: []` (pure); anything needing the host
belongs in an example.

What a wave package can add without touching the core:

| Contribution | Shape of the function | Notes |
|---|---|---|
| **Text animator** | `pub fn <name>(args…) -> blood_motion.layer.TextAnim` | build with `blood_motion.track.Track.of` — see `api.anim_rise` for the pattern |
| **Entrance / exit preset** | `pub fn <name>(base: f32, args…) -> blood_motion.track.Track` | or a function that mutates a `Layer` like `Layer.enter_rise` (must be declared in `layer.blood` to be a dot-method) |
| **Loop / idiom** | returns a `Track` | `loop_float`, `loop_breathe` in `api.blood` are the templates |
| **Transition** | `pub fn <name>(duration: f32, args…) -> blood_motion.timeline.Transition` | compose from the existing `Kind` values; a brand-new kind is a small, additive core edit (enum arm + `blend_shot` arm) |
| **UI component** | `pub fn <name>(args…) -> Vec<blood_motion.layer.Layer>` | return layers positioned around `(0, 0)`; the caller moves them or wraps them in `layer.group` |
| **Frame post effect** | `pub fn apply(buf: Vec<u8>, w: u64, h: u64, amount: f32) -> Vec<u8>` in `lib/fx.blood` + a `PostFx` variant in `lib/scene.blood` + `registry.post_by_name` arm | additive three-line core edit; keep it in one PR and one file |
| **Layer effect** | `lib/fx.blood` pixel helper + `Fx` variant in `lib/layer.blood` + `draw_pass` arm in `lib/scene.blood` | same rule: additive, one concept |

Text animators, presets and components need **zero core edits**. Transitions and pixel effects need
tiny additive enum arms; coordinate those in the PR description so reviewers know a shared enum
grew by one arm.

## Naming

- Files and effect names: lowercase, hyphen-free where Blood identifiers allow it —
  `glitch.blood`, `halftone.blood`, `karaoke.blood`. The *string* name in registries is camelCase
  or kebab-case interchangeably because lookups run through `blood_motion.textutil.normalize`.
- Factory functions: the effect name itself (`effects.glitch.glitch(duration)`), or a verb for
  presets (`anim_rise`, `enter_pop`).
- Namespaced modules for builtins: `blood_motion.<module>`; for wave packages:
  `effects.<group>.<name>`.
- Tests: `test "<behaviour statement>" { … }` — describe what must be true, not the function name.
- Example packages: `examples/<name>` with `namespace examples.<name>` and `pub fn main()`.

## Tests and checks

```sh
blood check            # every workspace member (types, ownership, capabilities)
blood test             # every member's *_tests.blood  (310 tests)
blood test lib/        # inner loop: engine only
blood test -k "trim"   # filter by test name
blood lint             # style advice
```

What the suite covers today (and what yours should cover too):

- **Unit tests** for math (easing endpoints and monotonicity, springs, keyframe interpolation).
- **Behaviour tests** for the renderer: determinism (same frame twice → identical bytes),
  masks/effects changing the expected pixels, timeline overlap maths.
- **A render-check**: a 160×90 scene rendered and asserted for specific pixel colours.
- **An ffmpeg smoke test** in `cli/app_tests.blood`: renders a 0.3 s MP4 with AAC and checks the
  MP4 signature. The whole suite runs in ~3 s.

CI (`.github/workflows/ci.yml`) installs Blood 0.0.26, clang, lld and ffmpeg, then runs
`blood check` and `blood test`.

## Rendered demos

`demos/` holds committed MP4s and screenshots so the README gallery always shows something real.
Regenerate after engine changes:

```sh
blood run examples.hello.main   -- render --out demos/hello.mp4
blood run examples.kinetic.main -- render --out demos/kinetic.mp4
blood run examples.promo.main   -- render --out demos/promo.mp4
blood run examples.promo.main   -- still --at 3.4 --out demos/promo-frame-2.png

# the showreel + its contact sheet
blood run examples.showreel.main -- render --out demos/showreel.mp4
python3 examples/showreel/contact_sheet.py demos/showreel.mp4 demos/showreel-contact-sheet.png
```

Keep the small demos short (≤ 10 s, 1280×720 at 60 fps, under ~1 MB); the showreel and the Muse
rebuild are the two full-length showcase pieces.

## Commits and PRs

- Small, focused commits; one feature per PR. Title: `fx: halftone`, `text: typewriter`, `ui: toast`.
- Do not commit scratch files, rendered `.tmp` outputs or machine-specific paths. `.gitignore`
  already excludes `*.tmp.mp4`, `*.tmp.wav`, `/out/`, `/target/`.
- PR description: what the effect does, a rendered frame (attach the PNG), the test names, and
  whether it touched a shared enum.
- `main` must stay green: `blood check && blood test` before every push.
