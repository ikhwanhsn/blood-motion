# effects.motion — particle systems, 2.5D camera and micro-motion

Wave-3 motion pack for Blood Motion: **23 particle systems**, **15 2.5D camera ops** and
**9 micro-motion helpers** (47 named effects). Everything is pure (`caps: []`), deterministic
from a seed, and frame-pure — every layer is built from `Track`s sampled from analytic curves,
seeded value-noise, or baked springs, so the same frame always renders the same pixels. No
wall-clock, no unseeded RNG.

```blood
// a particle system: configure a preset, get Vec<Layer>, add them to a scene
let pr = effects.motion.preset.p(640.0, 360.0)
pr.count = 40u64; pr.spread = 320.0; pr.color = blood_motion.color.hex("#ffd166")
for l in effects.motion.confetti.confetti(pr).view_of() { sc.add(l.clone()) }

// by name (case/separator-insensitive)
let layers = effects.motion.registry.particle_by_name("clickBurst", pr) ?? Vec.with_capacity(0u64)

// the 2.5D camera: stack ops, then wrap depth planes
let cam = effects.motion.camera.camera()
let cam = effects.motion.pan.pan(cam, -120.0, 0.0, 2.0, blood_motion.ease.OUT_CUBIC)
let cam = effects.motion.handheld.handheld(cam, 8.0, 1.1, 7u64, 2.0)
sc.add(effects.motion.parallax.parallax(cam, background_layers, 0.4, 640.0, 360.0))
sc.add(effects.motion.parallax.parallax(cam, foreground_layers, 1.4, 640.0, 360.0))

// micro-motion: wrap or retime a single layer
let card2 = effects.motion.wobble.wobble(card, 12.0, 4.0, 4.0, 0.8)
let ball2 = effects.motion.bezier.path_follow(ball, (80.0, 500.0), (300.0, 80.0), (900.0, 620.0), (1200.0, 200.0), 1.4, blood_motion.ease.IN_OUT_SINE, true)
```

Registry: `effects.motion.registry.names()` (47), `particle_names()` (23), `camera_names()` (15),
`micro_names()` (9), `has(name)`, `kind_of(name)`, `particle_by_name(name, preset)`.

## Shared particle preset — `effects.motion.preset.P`

Every particle system takes one `P` (`preset.p(x, y)` or `preset.shape(x, y, count, size, seed)`):

| Field | Default | Meaning |
|---|---|---|
| `count` | `24` | number of particles/emitters spawned |
| `size` | `8.0` | base radius / half-extent in px |
| `color` | white | primary colour |
| `color2` | light blue | secondary colour (particles pick between them per seeded lane) |
| `speed` | `140.0` | px/s travel speed (or frequency scale for ambient systems) |
| `gravity` | `0.0` | px/s² downward accel; `0` uses the system's natural default |
| `alpha` | `0.92` | peak opacity (0..1) |
| `spread` | `200.0` | scatter radius in px for fields, or cone/angle in degrees for bursts (per-system note below) |
| `seed` | `1` | integer seed — all randomness derives from it |
| `x`, `y` | `640, 360` | origin in px |
| `duration` | `2.0` | clip length in seconds all tracks span |
| `looping` | `true` | documented intent flag; wrapped systems always loop cleanly |

All builders return `Vec<blood_motion.layer.Layer>` positioned at `(x, y)` absolute frame
coordinates, ready for `sc.add(...)`. Use `preset.tone(pr, i)` for the seeded two-tone pick.

## A. Particle systems (23)

| Name | Builder | Motion & parameters |
|---|---|---|
| `sparkle` | `effects.motion.sparkle.sparkle(pr)` | Four-point stars (`size`, `spread` = scatter radius) twinkling in scale/opacity; `speed` scales twinkle frequency. |
| `confetti` | `effects.motion.confetti.confetti(pr)` | Tumbling rectangles launched in a `spread`-degree cone (180 = upward hemisphere) with gravity (dry default `640`), spin and burst fade. |
| `dust` | `effects.motion.dust.dust(pr)` | Soft slow motes drifting in a `spread`-px box on slow sine currents, fading in and out independently. |
| `blobs` | `effects.motion.blobs.blobs(pr)` | Large low-alpha colour orbs (radius `size * 3–6.5`) breathing and orbiting within `spread`. |
| `snow` | `effects.motion.snow.snow(pr)` | Flakes falling through a `spread`-wide × `0.7·spread`-tall column with sway; split into pass-aligned layers for seamless looping. |
| `bubbles` | `effects.motion.bubbles.bubbles(pr)` | Translucent outlined rings rising through a `spread` column, wobbling in size and x; pass-aligned looping. |
| `fireflies` | `effects.motion.fireflies.fireflies(pr)` | Dots wandering a `spread` field via two lanes of smooth seeded value noise while their glow pulses. |
| `clickBurst` | `effects.motion.click_burst.click_burst(pr)` | Ring of dots popping out from the origin with ease-out decel and shrink; `spread` jitters the ring in degrees. |
| `streaks` | `effects.motion.streaks.streaks(pr)` | Fast radial trail strokes shooting out and trimming themselves away (`TrimEnd`). |
| `speedLines` | `effects.motion.speed_lines.speed_lines(pr, angle_deg)` | Parallel anime speed streaks racing along `angle_deg` through a `spread`-wide band; pass-aligned looping. |
| `hearts` | `effects.motion.hearts.hearts(pr)` | Heart shapes (vector `heart_path`) popping out in a `spread`-degree cone, drifting under gravity (default `220`). |
| `emojiDots` | `effects.motion.emoji_dots.emoji_dots(pr)` | Warm-palette round dots each with a white highlight, bursting with gravity (default `360`) and spin. |
| `shapesBurst` | `effects.motion.shapes_burst.shapes_burst(pr)` | Cycles squares (`Rect`), triangles (`Path`) and rings (`Circle` stroke) per particle index. |
| `radialGlow` | `effects.motion.radial_glow.radial_glow(pr)` | Soft low-alpha glowing discs swelling outward within `spread`. |
| `magnetic` | `effects.motion.magnetic.magnetic(pr)` | Attractor particles spiralling inward from `spread` to the centre with cubic acceleration and shrinking scale. |
| `driftField` | `effects.motion.drift_field.drift_field(pr)` | Grid of dots whose offsets follow a smooth seeded value-noise flow field (`spread` box). |
| `orbitDots` | `effects.motion.orbit_dots.orbit_dots(pr)` | Satellites circling the origin on tilted elliptical orbits (radii from `spread`, speed scaled by `speed`). |
| `rain` | `effects.motion.rain.rain(pr)` | Fast slanted streaks falling through a `spread` band; pass-aligned looping. |
| `petals` | `effects.motion.petals.petals(pr)` | Tumbling ellipse petals falling with sway and spin; pass-aligned looping. |
| `pixelConfetti` | `effects.motion.pixel_confetti.pixel_confetti(pr)` | Square chips (size `size`, also the snap grid) bursting with gravity, positions snapped to the grid every sample. |
| `rippleRings` | `effects.motion.ripple_rings.ripple_rings(pr)` | `count` staggered outline rings expanding from `size` up to `spread`, thinning and fading. |
| `comet` | `effects.motion.comet.comet(pr)` | Bright head sweeping a quadratic arc across `spread` with `count` shrinking, lagging tail dots (`comet_arc` is the pure path helper). |
| `starfield` | `effects.motion.starfield.starfield(pr)` | Wide scatter of tiny stars (a few four-point stars) twinkling and barely drifting across `spread`. |

## B. 2.5D camera / motion (15)

`effects.motion.camera` holds `Cam` — additive x/y/zoom/rotate channels (`sample(cam, chan, t)`,
`combined(cam, chan, dur, n)`, `duration(cam)`, `camera()`), channel ids `0 = x, 1 = y, 2 = zoom,
3 = rotate`. Every op takes a `Cam` and returns a new one with a track stacked on, so ops compose
in any order. `camera.apply(cam, layers, depth, cx, cy)` wraps layers (authored around the origin)
in a group centred at `(cx, cy)`: offset is `-cam * depth`, zoom is `1 + (zoom - 1) * depth`,
rotation is `rotate * depth`.

| Name | Builder | What it does |
|---|---|---|
| `parallax` | `effects.motion.parallax.parallax(cam, layers, depth, cx, cy)` / `parallax_stack(cam, groups, depths, cx, cy)` | Camera wrapper applying per-group parallax depth (0 locked → 1 mid → 2+ foreground). |
| `pan` | `effects.motion.pan.pan(cam, dx, at, dur, ease)` | Horizontal camera slide `0 → dx`. |
| `tilt` | `effects.motion.pan.tilt(cam, dy, at, dur, ease)` | Vertical camera slide `0 → dy`. |
| `dollyZoom` | `effects.motion.dolly_zoom.dolly_zoom(cam, from_zoom, to_zoom, at, dur, ease)` | Zoom push where depth planes scale by `1 + (zoom-1)*depth` (background compresses vs foreground). |
| `handheldDrift` | `effects.motion.handheld.handheld(cam, amp, freq, seed, dur)` | Organic wobble from smooth value noise: x, 0.75·y and a whisper of rotation (`amp * 0.018` deg). |
| `cameraShake` | `effects.motion.shake.shake(cam, amp, dur, seed, decay)` | Impulse + exponential decay; seeded lissajous x/y plus rotation. |
| `rackFocus` | `effects.motion.rack_focus.rack_focus(layers, from_blur, to_blur, at, dur, steps)` | Animated blur: `steps` blurred copies of the group with triangle crossfade weights summing to 1. Returns `Vec<Layer>`. |
| `zoomThrough` | `effects.motion.zoom_through.zoom_through(cam, from_scale, to_scale, at, dur, ease)` / `zoom_through_layers(layers, cx, cy, from_scale, to_scale, at, dur, ease)` | Fast zoom flying past rest toward the next cut. |
| `floatingBob` | `effects.motion.float_bob.floating_bob(cam, amp, period, phase, dur)` | Idle hover: sine `amp` on y, 28% on x at half speed, faint rotation. |
| `mouseDriftParallax` | `effects.motion.mouse_parallax.mouse_drift(cam, amp, seed, dur)` | Slow pointer-follow drift (low-frequency seeded noise on x/y); pair with `parallax`. |
| `spotlightFollow` | `effects.motion.spotlight.spotlight_follow(w, h, tx, ty, radius, darkness, dur)` | Returns `[veil, light]`: a dark rect masked by an inverted feathered circle following the target tracks, plus a screen-blend light pool. |
| `dutchRotate` | `effects.motion.dutch.dutch_rotate(cam, deg, at, dur, ease)` | Cants the frame by `deg`. |
| `pushIn` | `effects.motion.push_in.push_in(cam, from_scale, to_scale, at, dur, ease)` | Slow steady zoom toward centre. |
| `swingTilt` | `effects.motion.swing.swing_tilt(cam, deg, period, decay, dur)` | Decaying pendulum rotation plus a small vertical bob. |
| `overshootSettle` | `effects.motion.settle.overshoot_settle(cam, dx, spring, dur)` | Arrives from an x offset with spring overshoot (plus a proportional zoom settle). |

## C. Micro-motion (9)

| Name | Builder | What it does |
|---|---|---|
| `followThrough` | `effects.motion.follow_through.follow_through(from, to, spring)` / `follow_layer(layer, dx, dy, spring)` | Spring-baked track with overshoot; `follow_layer` wraps a layer that springs in from `(dx, dy)`. |
| `squashStretch` | `effects.motion.squash.squash_stretch(layer, amount, at, dur, spring)` | Impact deformation baked into 30 time-sliced copies of the geometry (rect/round-rect/circle/ellipse/star reshape non-uniformly; path/text/group fall back to uniform scale). |
| `anticipation` | `effects.motion.anticipation.anticipate(layer, dx, dy, pull, spring, dur)` | Leans back by `(dx, dy)` over `pull` s, then springs forward past rest. |
| `wobble` | `effects.motion.wobble.wobble(layer, amp_deg, freq, decay, dur)` | Damped rotational shudder around the layer pivot (`freq` cycles/s). |
| `pendulum` | `effects.motion.pendulum.pendulum(layer, amp_deg, period, phase, dur)` | Continuous seam-free sine rotation. |
| `orbit` | `effects.motion.orbit.orbit(layer, cx, cy, radius, ry_ratio, freq, phase, dur)` | Elliptical orbit around an arbitrary centre. |
| `breathingPulse` | `effects.motion.breathing.breathing_pulse(layer, amount, period, phase, dur)` | Smooth scale pulse around the base scale. |
| `jiggle` | `effects.motion.jiggle.jiggle(layer, amp, freq, seed, dur)` | Deterministic high-frequency seeded jitter on x, y and rotation. |
| `pathFollow` | `effects.motion.bezier.path_follow(layer, p0, p1, p2, p3, dur, ease, face_tangent)` (+ `bezier_point`, `bezier_tangent_deg`) | Moves a layer along a cubic Bézier with an ease; optionally faces the tangent. |

## Tests

`particles_tests.blood`, `camera_tests.blood`, `micromotion_tests.blood` and `render_tests.blood`
cover registry coverage, seed determinism, parameter respect, gravity/fade behaviour, pass-aligned
looping, camera channel stacking, parallax depth scaling, decaying shake, rack-focus weights,
squash recovery, spring overshoot and real rendered frames.

```sh
blood check && blood test effects/motion/
blood run examples.motiongallery.main -- sheet --out demos/motion-effects-contact-sheet.png
blood run examples.motiongallery.main -- render --out demos/motion-showcase.mp4
```
