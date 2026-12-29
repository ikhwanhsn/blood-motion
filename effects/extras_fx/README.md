# effects.extras_fx — Wave 5 framebuffer ops (14)

Pure RGBA8 operations on a straight-alpha `w * h * 4` framebuffer, filling the colour/optical
gaps from the Wave 5 catalogue audit. Every op is deterministic, allocation-friendly and
available as a plain function; no core edits or host access (`caps: []`).

```blood
let buf = blood_motion.scene.render_frame(scene, fonts, frame)
let inverted = effects.extras_fx.invert_hit.invert_hit(buf, w, h, 1.0)
let graded = effects.extras_fx.bleach_bypass.bleach_bypass(inverted, w, h, 0.8)
```

Registry: `effects.extras_fx.registry.names()` (14), `has(name)`.

| # | Effect | Module | Signature | What it does |
|---|---|---|---|---|
| 1 | `invertHit` | `invert_hit` | `(src, w, h, amount)` | Blends towards an RGB negative (alpha kept). |
| 2 | `bleachBypass` | `bleach_bypass` | `(src, w, h, amount)` | Desaturate + contrast lift + highlight wash. |
| 3 | `selectiveColor` | `selective_color` | `(src, w, h, keep, tolerance, amount)` | Keeps colours near `keep`, desaturates the rest. |
| 4 | `heatHaze` | `heat_haze` | `(src, w, h, t, amp)` | Fine time-driven horizontal turbulence shimmer. |
| 5 | `fisheye` | `fisheye` | `(src, w, h, strength)` | Barrel/pincushion lens distortion. |
| 6 | `kaleidoscope` | `kaleidoscope` | `(src, w, h, segments)` | Mirrors the frame into radial wedges. |
| 7 | `tvStatic` | `tv_static` | `(src, w, h, t, amount)` | Animated black-and-white static with tear lines. |
| 8 | `interferenceBars` | `interference_bars` | `(src, w, h, t, amount)` | Soft vertical signal bars rolling across the frame. |
| 9 | `twirl` | `twirl` | `(src, w, h, angle_deg)` | Rotates pixels around the centre with radial falloff. |
| 10 | `bulgePinch` | `bulge_pinch` | `(src, w, h, amount)` | Magnifies (positive) or squeezes (negative) the centre. |
| 11 | `crtCurvature` | `crt_curvature` | `(src, w, h, amount)` | Barrel CRT tube bend, phosphor boost and scanlines. |
| 12 | `echoFeedback` | `echo_feedback` | `(src, w, h, scale)` | Stacks shrinking, fading copies for a feedback trail. |
| 13 | `colorWipe` | `color_wipe` | `(src, w, h, progress, angle, saturation)` | Mono-to-colour sweep across the frame. |
| 14 | `asciiRender` | `ascii_render` | `(src, w, h, cell, ink, paper)` | Samples luminance on a cell grid and draws density glyph blocks. |

## Tests

`extras_fx_tests.blood` checks registry coverage, predictable colour transforms, determinism and
size preservation for all ops, and runs ops on a rendered `Scene` framebuffer. The contact sheet in
`examples/extrasgallery` shows every op applied to the same source frame.
