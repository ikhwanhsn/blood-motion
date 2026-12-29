# effects.transitions — transition & reveal pack

A pure (`caps: []`) Blood Motion package with **39 named transitions** and **19 reveal helpers**.
Every transition wraps a small additive `Kind` arm in `lib/timeline.blood`; the presets here only
compose named kinds, durations and eases. Everything is frame-pure and deterministic (no
wall-clock, no unseeded RNG — the noise/block patterns use fixed integer hashes and seeds).

- Transitions resolve by name: `effects.transitions.registry.by_name("zoom-blur-out", 0.37)`.
- `effects.transitions.registry.names()` / `reveal_names()` list every name.
- `effects.transitions.timings.reference_windows()` reproduces the four bespoke reference-ad
  timings from the BLMO-2 teardown (zoom-blur 0.37 s, collapse-to-dot 0.07 s, blur-white 0.33 s,
  white bloom 0.08 s) plus the end fade, and `reference_transition(name)` builds them at their
  measured durations.

## Transitions (39)

| Name | Module | What it does |
|---|---|---|
| `hard-cut` | `cut` | Zero-overlap cut on the beat. |
| `blur-dissolve` | `cut` | Blur cross-dissolve (16 px radius at the midpoint). |
| `flash-white` | `cut` | White flash peaking mid-dissolve. |
| `dip-white` | `cut` | Dip through white. |
| `dip-black` | `cut` | Dip through black. |
| `cover-push` | `cut` | Rigid push where both shots travel together. |
| `zoom-blur-out` | `zoom_blur` | Outgoing zoom-blurs away while incoming settles from larger (reference 8.20–8.57). |
| `zoom-blur-in` | `zoom_blur` | Heavier blur lifts off the incoming shot as it settles. |
| `collapse-to-dot` | `collapse_dot` | Outgoing shrinks toward the centre into white, then the next shot arrives (reference 9.40–9.47). |
| `blur-white-dissolve` | `blur_white` | Defocused cross-dissolve washing through white at the midpoint (reference 25.27–25.60). |
| `white-bloom` | `white_bloom` | Cross-dissolve with a wide blurred halo bloom through white (reference 33.10–33.18). |
| `luma-wipe` | `luma_wipe` | Brightness-threshold dissolve on a deterministic value-noise matte with a soft edge. |
| `iris-wipe` | `shape_wipes` | Circular iris opening from the centre. |
| `diamond-wipe` | `shape_wipes` | Diamond expanding from the centre. |
| `stripes-wipe` | `shape_wipes` | Eight horizontal bands sweeping in alternating directions. |
| `checkerboard-wipe` | `shape_wipes` | Checkerboard cells popping in an alternating staggered order. |
| `diagonal-wipe` | `shape_wipes` | 45° diagonal wipe with a soft edge. |
| `barn-doors` | `shape_wipes` | Two vertical panels parting from the centre line. |
| `clock-wipe` | `shape_wipes` | Clock / radial sweep starting at 12 o'clock. |
| `star-wipe` | `shape_wipes` | Five-pointed star mask growing from the centre. |
| `box-wipe` | `shape_wipes` | Rectangular box opening from the centre. |
| `push-left` | `push_slide` | Incoming enters from the right, pushing content left. |
| `push-right` | `push_slide` | Incoming enters from the left, pushing content right. |
| `push-up` | `push_slide` | Incoming enters from below, pushing content up. |
| `push-down` | `push_slide` | Incoming enters from above, pushing content down. |
| `parallax-push` | `push_slide` | Push where the outgoing shot trails at 0.55× speed (parallax offset). |
| `whip-pan` | `whip_pan` | Horizontal whip pan with directional motion blur. |
| `whip-pan-vertical` | `whip_pan` | Vertical whip pan with directional motion blur. |
| `slide-rotate` | `slide_rotate` | Incoming slides in rotated −7° and settles flat while outgoing counter-rotates. |
| `glitch-dissolve` | `glitch_dissolve` | Row-band glitch dissolve with horizontal jitter and RGB split. |
| `pixel-dissolve` | `pixel_dissolve` | Mosaic block dissolve: 28-column cells flip in deterministic hash order. |
| `curtain` | `curtain` | Soft feathered panels split left/right from the centre. |
| `curtain-vertical` | `curtain` | Soft feathered panels split up/down from the centre. |
| `page-flip` | `page_flip` | Right-to-left page peel with a folded edge and cast shadow. |
| `ripple-wipe` | `ripple_wipe` | Radial wavefront reveal with a wavy leading edge. |
| `light-leak-wipe` | `light_leak` | Left-to-right wipe with a warm additive light band at the edge. |
| `zoom-through` | `zoom_through` | Scales up to a cut, incoming settles from a slightly larger scale. |
| `spiral` | `spiral` | Polar spiral sweep from the centre (2.5 turns). |
| `gradient-sweep` | `gradient_sweep` | Soft smoothstepped diagonal sweep with a white sheen band. |

Every transition takes the duration as its first argument, e.g.
`effects.transitions.zoom_blur.zoom_blur_out(0.37)`.

## Reveal helpers (19)

Layer presets: keyframe tracks (layer-local time) and alpha masks (scene time, offset by the
layer's `from` so `delay` is always measured from the moment the layer starts).

| Name | Function | What it does |
|---|---|---|
| `reveal-fade-up` | `reveal_fade_up(l, delay, dur, dy)` | Fade in while rising from `dy` px below. |
| `reveal-slide-x` | `reveal_slide_x(l, delay, dur, dx)` | Fade in while sliding horizontally by `dx`. |
| `reveal-pop` | `reveal_pop(l, delay, dur, from_scale)` | Fade + back-eased scale pop to the base scale. |
| `reveal-spin` | `reveal_spin(l, delay, dur, deg)` | Fade in while spinning from `deg` into place. |
| `grid-stagger` | `grid_stagger(l, index, cols, stagger, dur, dy)` | Grid stagger: rise/fade with a row+column delay. |
| `masked-text-reveal` | `masked_text_reveal(l, cx, cy, w, h, delay, dur)` | Feathered rect mask slides left→right across text. |
| `masked-text-reveal-down` | `masked_text_reveal_down(...)` | Feathered rect mask slides top→bottom. |
| `mask-wipe-x` | `mask_wipe_x(l, cx, cy, w, h, reverse, delay, dur, feather)` | Horizontal mask wipe (optionally reversed). |
| `mask-wipe-y` | `mask_wipe_y(l, cx, cy, w, h, reverse, delay, dur, feather)` | Vertical mask wipe (optionally reversed). |
| `clip-rect-reveal` | `clip_rect_reveal(l, cx, cy, w, h, corner, delay, dur)` | Hard clip rect growing from `tl`/`tr`/`bl`/`br` with the corner pinned. |
| `radial-sweep-reveal` | `radial_sweep_reveal(l, cx, cy, r, delay, dur, feather)` | Feathered circle mask expanding from a point. |
| `iris-reveal` | `iris_reveal(l, cx, cy, r, delay, dur)` | Hard-edged iris reveal. |
| `curtain-reveal` | `curtain_reveal(l, cx, cy, w, h, delay, dur)` | Soft rect mask opening from the centre. |
| `box-reveal` | `box_reveal(l, cx, cy, w, h, delay, dur)` | Hard-edged rect mask opening from the centre. |
| `line-draw-reveal` | `line_draw_reveal(l, delay, dur)` | Trims a stroked line/path on with `TrimEnd`. |
| `underline` | `underline(x, y, w, thickness, color, delay, dur)` | Builds an underline line layer that draws on left→right. |
| `text-char-cascade` | `text_char_cascade(stagger, dur, dy) -> TextAnim` | Per-character rise + fade. |
| `text-word-cascade` | `text_word_cascade(stagger, dur, dy) -> TextAnim` | Per-word rise + fade. |
| `text-stagger-scale` | `text_stagger_scale(stagger, from_scale) -> TextAnim` | Per-character scale pop. |

Helper: `stagger_delay(index, cols, stagger)` returns the row-major grid delay.

## Usage

```blood
// transitions
tl.add(shot_a)
tl.link(effects.transitions.registry.by_name("zoom-blur-out", 0.37) ?? effects.transitions.cut.hard_cut())
tl.add(shot_b)
// or directly
tl.link(effects.transitions.blur_white.blur_white_dissolve(0.33))

// reveals
let title = blood_motion.layer.text("Introducing", 96.0, "bold")
title.move_to(640.0, 360.0)
effects.transitions.reveals.masked_text_reveal(mut title, 640.0, 360.0, 620.0, 120.0, 0.1, 0.5)
sc.add(title)
```

## Demo gallery

`examples/transitions` renders any named transition between two labelled shots (`SHOT A` →
`SHOT B`, with the transition name on both cards):

```sh
blood run examples.transitions.main -- still  --at 0.45 --transition zoom-blur-out --out still.png
blood run examples.transitions.main -- render --transition zoom-blur-out --out clip.mp4 --muted
sh examples/transitions/render_gallery.sh /tmp/transitions-gallery
```

The gallery script renders all 39 stills + clips, concatenates them into `transitions.mp4`, and
tiles labelled contact sheets `contact-1.png` / `contact-2.png` with
`effects/transitions/contact_sheet.py`. Committed copies live in `demos/`.

## Tests

`blood test effects/transitions` — 15 tests: name registry coverage, every transition renders
deterministically and blends somewhere, hard-cut overlap maths, centre/corner pixel assertions
for iris/collapse/push/barn-doors/curtain, reference timing windows, deterministic noise/block
transitions, reveal track/mask values, and a rendered clip-rect growth check.
