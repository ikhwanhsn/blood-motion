# effects.extras — Wave 5 layer-effect pack (70 effects)

A pure (`caps: []`), deterministic pack of 70 named layer-level effects that fills the Easy/Medium
gaps found in the Wave 5 catalogue audit (`docs/catalog-coverage.md`). Every effect is one module
file, registered by name in `effects.extras.registry` (family lists + `names()` + `has()`), built
only on the public `blood_motion` layer/track API, with behavioural + render tests in
`extras_tests.blood`.

```blood
for l in effects.extras.title_stack.title_stack("NEW", "Headline", "Subtitle", 96.0, "bold", ink, accent, 640.0, 360.0, 0.12).view_of() { sc.add(l.clone()) }
sc.add(effects.extras.star_pop.star_pop(5u64, 90.0, 40.0, gold, 0.0, 0.5, 120.0))
let tl_zoom = effects.extras.zoom_out.zoom_out(0.4, 0.4)   // drop into Timeline.link
```

Registry: `effects.extras.registry.names()` (70), `count()`, `has(name)`,
and family lists `text_names()` (9), `shape_names()` (14), `ui_names()` (14), `motion_names()` (12),
`bg_names()` (7), `audio_names()` (7), `dataviz_names()` (3), `transitions_names()` (4).

## Text (`extras_text`)

| Effect | Module | What it does |
|---|---|---|
| `title_stack` | `title_stack` | Eyebrow, headline and subhead enter in sequence with offset timing. |
| `marker_highlight` | `marker_highlight` | A coloured swipe grows behind the words before the text settles over it. |
| `strikethrough` | `strikethrough` | A strike line draws across text to negate it. |
| `blur_in` | `blur_in` | Text resolves from blurred to sharp through crossfading blur copies. |
| `neon_flicker` | `neon_flicker` | Text sparks on with a neon glow and deterministic flicker, then holds. |
| `word_carousel` | `word_carousel` | A fixed lead word stays while alternatives roll through beside it. |
| `text_explode` | `text_explode` | Characters scatter with rotation, then fly back together into a line. |
| `sticker_pop` | `sticker_pop` | Chunky outlined text pops in with rotation and a spring bounce. |
| `text_on_path` | `text_on_path` | Glyphs flow along an arbitrary cubic Bézier path, rotated to the tangent. |

## Shape (`extras_shape`)

| Effect | Module | What it does |
|---|---|---|
| `radial_repeater` | `radial_repeater` | Clones a prototype radially with incremental rotation and staggered pop-in. |
| `grid_repeater` | `grid_repeater` | Clones a prototype across rows/columns with a staggered reveal. |
| `dashed_marquee` | `dashed_marquee` | Dashes ride a circle, rotating continuously as a marching stroke loop. |
| `sine_wave_line` | `sine_wave_line` | A bead row traces a travelling sine wave out of phase. |
| `star_pop` | `star_pop` | A star scales in with spring overshoot and a quick spin. |
| `dotted_path` | `dotted_path` | Dots appear sequentially along a cubic Bézier path. |
| `conic_sector` | `conic_sector` | Wedges fill a circle clockwise to reveal a coloured sector. |
| `spirograph` | `spirograph` | A hypotrochoid curve traces itself with a trimmed stroke. |
| `scribble` | `scribble` | A chaotic seeded squiggle draws on along its path. |
| `dot_grid_pulse` | `dot_grid_pulse` | A dot matrix scales in a travelling wave. |
| `liquid_fill` | `liquid_fill` | A wave-topped fill rises inside a masked rounded container. |
| `isometric_stack` | `isometric_stack` | Parallelogram plates lift off into a stepped isometric stack. |
| `corner_radius_morph` | `corner_radius_morph` | Corners round from sharp to pill through crossfaded steps. |
| `rect_to_pill` | `rect_to_pill` | A small square expands into a full pill with rounded ends. |

## UI (`extras_ui`)

| Effect | Module | What it does |
|---|---|---|
| `recording_frame` | `recording_frame` | Corner brackets, pulsing REC dot, label and timer. |
| `onboarding_dots` | `onboarding_dots` | Page indicator dots swell and shrink as steps change. |
| `bottom_sheet` | `bottom_sheet` | Modal panel slides up from the bottom while the backdrop dims. |
| `cta_pulse` | `cta_pulse` | A CTA pill pulses with an expanding glow ring. |
| `heart_pop` | `heart_pop` | A heart springs in, floats up and fades. |
| `reaction_burst` | `reaction_burst` | Pips radiate out of a button and fade. |
| `checklist_tick` | `checklist_tick` | Items tick off one by one with a line-drawn checkmark. |
| `keyboard_overlay` | `keyboard_overlay` | Shortcut keycaps where the pressed key lights and depresses. |
| `search_dropdown` | `search_dropdown` | Query types into a search pill and suggestions reveal beneath. |
| `qr_reveal` | `qr_reveal` | A deterministic QR-style grid blooms in under a scanning line. |
| `button_press` | `button_press` | Button lifts on hover and depresses with a spring on click. |
| `badge_pop` | `badge_pop` | A circular badge punches in with overshoot and rotation. |
| `logo_shine` | `logo_shine` | A specular sweep passes across the wordmark, masked to glyphs. |
| `chat_conversation` | `chat_conversation` | Message bubbles arrive sequentially, alternating sides. |

## Motion / particles (`extras_motion`)

| Effect | Module | What it does |
|---|---|---|
| `crash_zoom` | `crash_zoom` | Rapid zoom punch into a centred group with overshoot settle. |
| `balloon_release` | `balloon_release` | Balloons rise with sway and drift out of frame. |
| `cursor_spark_trail` | `cursor_spark_trail` | Sparks drop off a travelling cursor and fade. |
| `starfield_warp` | `starfield_warp` | Stars streak radially outward past the camera. |
| `particle_trail` | `particle_trail` | Particles spawn along a moving point and shrink away. |
| `smoke` | `smoke` | Soft plumes rise, swell and dissipate. |
| `embers` | `embers` | Glowing sparks rise, flicker and fade. |
| `vortex_spiral` | `vortex_spiral` | Particles spiral inward, accelerating toward the centre. |
| `magic_swirl` | `magic_swirl` | Curved sparkle spiral coils around an object while twinkling. |
| `paper_streamers` | `paper_streamers` | Confetti ribbons curl, tumble and fall. |
| `god_rays` | `god_rays` | Soft light wedges fan from a source and rotate slowly. |
| `plexus_network` | `plexus_network` | Drifting nodes connect with thin lines when close. |

## Background (`extras_bg`)

| Effect | Module | What it does |
|---|---|---|
| `retro_grid` | `retro_grid` | Wireframe perspective grid racing toward a neon horizon. |
| `iridescent_gradient` | `iridescent_gradient` | Holographic sheen from layered drifting gradient blobs. |
| `comic_halftone_burst` | `comic_halftone_burst` | Radial speed-line wedges and dots fan from a focal point. |
| `noise_dissolve_backdrop` | `noise_dissolve_backdrop` | A grain field of cells flickers in and out over a wash. |
| `geometric_tiles` | `geometric_tiles` | Truchet-style grid of quarter-circle arcs rotating in place. |
| `wave_mesh` | `wave_mesh` | Dot lattice undulates like a wireframe terrain. |
| `matrix_rain` | `matrix_rain` | Columns of falling glyphs cascade down a dark field. |

## Audio-reactive (`extras_audio`)

All take a `blood_motion.audio.Analysis` (from `blood_motion.audio.analyze`).

| Effect | Module | What it does |
|---|---|---|
| `waveform_bars` | `waveform_bars` | Bars grow from a baseline with the audio amplitude. |
| `spectrum_bars` | `spectrum_bars` | The eight FFT bands animate as a bar chart. |
| `oscilloscope` | `oscilloscope` | Bead trace follows the scrolling waveform. |
| `volume_meter` | `volume_meter` | VU-style segments light up with loudness. |
| `circular_waveform` | `circular_waveform` | Ring of beads pulses radially with amplitude. |
| `voiceover_waveform_progress` | `voiceover_waveform_progress` | Waveform strip whose played portion fills with accent colour. |
| `beat_particle_burst` | `beat_particle_burst` | Rings of dots explode outward on each detected beat. |

## Data viz (`extras_dataviz`)

| Effect | Module | What it does |
|---|---|---|
| `word_cloud` | `word_cloud` | Words pop in at varied sizes and rotations around the origin. |
| `network_graph` | `network_graph` | Nodes and links grow outward from a root node. |
| `candlestick` | `candlestick` | Wicks and bodies build left to right from OHLC arrays. |

## Transitions (`extras_transitions`)

Presets over existing timeline `Kind` arms — no core edits.

| Effect | Module | What it does |
|---|---|---|
| `zoom_out` | `zoom_out` | Outgoing shot shrinks away as the incoming shot settles. |
| `directional_blur` | `directional_blur` | Blur cross-dissolve between shots. |
| `swipe_up` | `swipe_up` | Vertical social-feed push transition. |
| `speed_ramp` | `speed_ramp` | Motion-blur whip with an accelerating ease. |

## Gallery & tests

```sh
blood test effects/extras/
blood run examples.extrasgallery.main -- sheet --out renders/BLMO-22/extras-contact-sheet.png
blood run examples.extrasgallery.main -- render --out renders/BLMO-22/extras-showcase.mp4
```

`examples/extrasgallery` renders a labelled 1680×2290 contact sheet of every name in this package
and `effects.extras_fx`, plus a 5-shot showcase MP4 with transitions and audio.
