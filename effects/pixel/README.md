# effects.pixel — the Wave 2 pixel effect stack

45 named, deterministic pixel effects operating on a straight-alpha RGBA8 framebuffer. Every op
is a pure function of `(pixels, t, frame)` — no wall-clock, no unseeded RNG — and is available
three ways:

```blood
// frame-level post effect (whole frame)
sc.post(effects.pixel.presets.post(effects.pixel.presets.halftone(6.0, 45.0)))

// via the core registry by name (single scalar parameter)
sc.post(blood_motion.registry.post_by_name("halftone", 6.0) ?? blood_motion.scene.PostFx.Pixel(effects.pixel.presets.box_blur(4.0)))
let op = effects.pixel.registry.op_by_name("ripple", 8.0)

// per-layer effect (processes only that layer's raster pass)
layer.add_fx(effects.pixel.presets.layer_effect(effects.pixel.presets.pixelate(8.0)))
```

Keyframed strength: wrap any op in `PostFx.PixelTrack { op, amount }` — `amount` scales the op's
primary strength parameter over time (e.g. a dissolve `amount` 0→1, a ripple `amp`, a bloom radius).

The package lives in the core as additive arms only: `blood_motion.fx.PixelOp` + pixel helpers in
`lib/fx.blood`, `PostFx.Pixel/PixelTrack/LumaMatte/AlphaMatte` in `lib/scene.blood`,
`layer.Fx.Pixel` + `layer.pixel_fx` in `lib/layer.blood`, names in `lib/registry.blood`.

## Effects

### Blur
| Name | One-line description |
|---|---|
| `motionBlur` | Directional blur along `angle` degrees over `length` px, averaged over `samples`. |
| `zoomBlur` | Radial zoom-scaling blur about the frame centre (`amount`, `samples`). |
| `radialBlur` | Rotational/spin blur around the centre, spread in degrees (`amount`, `samples`). |
| `boxBlur` | True single-pass separable box blur of radius `radius` px. |
| `gaussianBlur` | Gaussian-like blur via three box passes per axis (`radius`). |
| `frostedGlass` | Blur with a deterministic per-frame grain speckle overlay (backdrop glass). |

### Dissolve & distortion
| Name | One-line description |
|---|---|
| `noiseDissolve` | Per-pixel dissolve: value-noise threshold clears pixels as `amount` 0→1 (per-layer dissolve, time-evolving grain). |
| `particleDissolve` | Block-particle dissolve: square cells of `size` px vanish by hash order as `amount` rises. |
| `displace` | Value-noise displacement map warping pixels by `amount` px at noise `scale`. |
| `ripple` | Radial sinusoidal ripple around centre (`amp` px, `wavelength` px, `speed` rad/s); phase advances with `t`. |
| `wave` | Horizontal sine wave warp (`amp`, `wavelength`, `speed`); phase advances with `t`. |
| `pixelate` | Mosaic/pixelation by sampling block centres at cell size `cell` px. |

### Colour & grading
| Name | One-line description |
|---|---|
| `posterize` | Quantizes each RGB channel into `levels` flat steps. |
| `threshold` | Hard luminance cut to black/white above/below `level` (0..1). |
| `duotone` | Maps luminance onto a `dark → light` two-colour ramp. |
| `tritone` | Maps luminance onto a `dark → mid → light` three-colour ramp. |
| `levels` | Input black/white point remap plus gamma (`black`, `white`, `gamma` in 0..1). |
| `curves` | Smoothstep S-curve blended by `amount` (negative flattens). |
| `hueShift` | Rotates hue by `degrees` with the standard luminance-preserving matrix. |
| `saturation` | Scales chroma about luminance (`0` grey, `1` unchanged, `>1` boosted). |
| `brightness` | Additive brightness lift in 0..1 units (`amount`, negative darkens). |
| `contrast` | Scales around mid-grey (`1` unchanged, `2` doubles contrast). |
| `colorMatrix` | 3×4 LUT-style colour matrix (`ColorMatrix` struct: 9 gains + 3 offsets). |

### Depth, light & shadow
| Name | One-line description |
|---|---|
| `innerShadow` | Darkens the inside edge of opaque areas with a blurred offset silhouette (`dx, dy, blur, opacity`). |
| `bevel` | Directional luminance-gradient emboss lighting for raised edges (`size, depth, angle`). |
| `emboss` | Classic grey 3×3 diagonal gradient emboss (`amount`). |
| `exposureFlash` | Blends the frame toward a colour (`amount`, `color`) for flash/white-out moments. |
| `bloom` | Bright-pass (above `threshold`) blurred by `radius` and screened back with `intensity`. |
| `lightLeak` | Soft radial additive colour leak at `(x, y)` fractions with `radius` of diagonal, `intensity`, `color`. |
| `softShadow` | Adds a blurred, offset black silhouette underneath the layer's alpha (`dx, dy, blur, opacity`). |

### Texture & film
| Name | One-line description |
|---|---|
| `scanlines` | Darkens every `spacing`-px row by `opacity` for `thickness` px. |
| `glitch` | RGB-split blocks + per-band row shifts + horizontal streak/datamosh rows; seed advances per frame. |
| `vhsWobble` | Per-row sinusoidal horizontal wobble plus occasional noise lines and slight chroma split; time-evolving. |
| `halftone` | Dot halftone screen: ink coverage from luminance on a rotated `angle` grid of `cell` px. |
| `halftoneLine` | Rotated line-screen halftone (`cell`, `angle`). |
| `halftoneCMYK` | Four rotated dot screens approximating C/M/Y/K separations (`cell`). |
| `dotMatrix` | Signature dot-matrix background overlay: dark dots in drifting 4×4-cell micro-grid patches (`cell, dot, opacity, seed, drift`). |
| `filmGrain` | Multi-channel grain with luminance + chroma noise, grain `size` px, seed advances per frame. |
| `softVignette` | Smooth coloured vignette from `radius` (0..1) with `softness`, `strength` and `color`. |

### Optical & edges
| Name | One-line description |
|---|---|
| `chromaRadial` | Radial chromatic aberration: R expands and B contracts about the centre by `amount`. |
| `chromaDirectional` | Directional RGB split along `angle` by `amount` px (R one way, B the other). |
| `sharpen` | Unsharp mask: adds `amount × (src − blur2)` clamped. |
| `edgeDetect` | Sobel edge magnitude on luminance, scaled by `amount` (grey output). |
| `lumaMatte` | Scene post effect: masks the frame by another layer's luminance (`LumaMatte { layer, strength }`). |
| `alphaMatte` | Scene post effect: masks the frame by another layer's alpha (`AlphaMatte { layer, strength }`). |

## Animation notes

- Time-evolving automatically from the frame index: `noiseDissolve`, `particleDissolve` (grain pattern),
  `frostedGlass`/`filmGrain` (grain seed), `ripple`/`wave` (phase from `t`), `glitch` (seed + frame),
  `vhsWobble` (wobble phase + noise lines), `dotMatrix` (`drift × t`).
- Static ops (`posterize`, `levels`, blurs, halftones, …) are frame-independent; use
  `PostFx.PixelTrack { op, amount }` to animate their primary strength parameter with any `Track`.
- Everything is deterministic: the same `(op, t, frame)` always produces the same bytes.

## Tests and demo

```sh
blood test effects/                                   # 18 behavioural + render tests
blood run examples.pixelgallery.main -- sheet --out demos/pixel-effects-contact-sheet.png
blood run examples.pixelgallery.main -- render --out demos/pixel-showcase.mp4
```

The gallery (`examples/pixelgallery`) renders all 45 effects into a labelled 1920×1512 contact
sheet (`demos/pixel-effects-contact-sheet.png`) and an 8-effect showcase MP4
(`demos/pixel-showcase.mp4`, 1280×720 with blur transitions).
