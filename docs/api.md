# Blood Motion API

Everything is in the `blood_motion` package (namespace prefix `blood_motion.*`), except the CLI
app in `blood_motion_cli` (`blood_motion_cli.app`). The engine is pure: `caps: []`, no `std.sys`.
File and process access live only in the CLI package.

> **Package READMEs.** This file documents the core engine. Each package under `effects/` has its
> own README with its full API — see the [package index](packages.md) for
> [backgrounds](../effects/backgrounds/README.md), [captions](../effects/captions/README.md),
> [dataviz](../effects/dataviz/README.md), [icons](../effects/icons/README.md),
> [media](../effects/media/README.md), [motion](../effects/motion/README.md),
> [pixel](../effects/pixel/README.md), [sound](../effects/sound/README.md),
> [templates](../effects/templates/README.md), [transitions](../effects/transitions/README.md),
> [typeanim](../effects/typeanim/README.md) and [uikit](../effects/uikit/README.md).

A composition is:

```
FontBook  ──┐
Scene     ──┼─► render_frame(scene, fonts, frame) ─► Vec<u8> RGBA (w*h*4)
Timeline  ──┘   (shots + transitions, same call signature)
```

## 1. Scenes

```blood
let sc = blood_motion.scene.scene(1280u64, 720u64, 60u64, 2.0)   // w, h, fps, duration (s)
sc.background(blood_motion.color.hex("#eef1ff"))
sc.add(layer)                       // append a layer (draw order = add order)
sc.post(blood_motion.scene.PostFx.Vignette(0.25))
sc.set_audio(plan)                  // optional AudioPlan
let buf = blood_motion.scene.render_frame(sc, fonts, 42u64)       // frame → RGBA8 bytes
let svg = blood_motion.scene.scene_svg(sc, fonts, 42u64)          // debug: the vector document
```

`Scene` fields: `w`, `h`, `fps`, `duration`, `bg` (`Rgba`, alpha 0 = transparent), `layers`, `fx`,
`audio`. `frame_count(sc)` gives the number of frames.

Frame-level post effects (`blood_motion.scene.PostFx`):

| Effect | Signature | Notes |
|---|---|---|
| `Vignette` | `PostFx.Vignette(strength)` | 0..1 darkening toward the corners |
| `Grain` | `PostFx.Grain(amount)` | deterministic per-pixel, per-frame film grain |
| `Chroma` | `PostFx.Chroma(pixels)` | shifts the R and B channels apart |
| `Glow` | `PostFx.Glow { radius, intensity }` | blurred screen of the whole frame |

## 2. Colours and paints

```blood
let c = blood_motion.color.hex("#4f46e5")        // #RGB, #RRGGBB or #RRGGBBAA
let w = blood_motion.color.WHITE                  // BLACK, TRANSPARENT too
let soft = c.with_alpha(0.16)
let mixed = blood_motion.color.mix(c, blood_motion.color.BLACK, 0.5)
let g = blood_motion.color.linear(c, blood_motion.color.hex("#a855f7")).angle(45.0)   // degrees
let g2 = g.stops_of([blood_motion.color.stop(0.0, red), blood_motion.color.stop(0.6, purple), blood_motion.color.stop(1.0, blue)])
```

Paints (`blood_motion.color.Paint`): `Paint.None`, `Paint.Solid(rgba)`,
`Paint.Gradient(linear)`. Assign with `layer.fill(rgba)`, `layer.fill_hex("#...")`,
`layer.fill_paint(paint)`, `layer.stroke(rgba, width)`, `layer.stroke_hex("#...", width)`,
`layer.stroke_paint(paint, width)`.

## 3. Layers

```blood
let card = blood_motion.layer.round_rect(520.0, 280.0, 36.0)   // centred on its position
card.move_to(900.0, 360.0)
card.fill(blood_motion.color.WHITE)
card.alpha(0.96)
card.add_fx(blood_motion.layer.shadow(0.0, 26.0, 44.0, 0.22))
```

Constructors (`blood_motion.layer`): `rect(w, h)`, `round_rect(w, h, rx)`, `circle(r)`,
`ellipse(rx, ry)`, `star(points, outer, inner)`, `line(dx, dy)`, `path(d)`,
`text(content, px, font)`, `group(children)`.

Shape geometry is centred on the layer's `(x, y)`. Text is anchored by `anchor`:

| `anchor` | Position of `(x, y)` |
|---|---|
| `Anchor.Center` (default) | centre of the text block |
| `Anchor.Baseline` | horizontal centre on the first baseline |
| `Anchor.TopLeft` | top-left corner of the block (left-aligned origin) |

Use `align("left" | "center" | "right")` to align lines inside a multi-line block (a `\n` in the
content starts a new line), `leading(factor)` for line height, and `tracking(px)` for letter spacing.

Mutators (call as `l.name(args)`; they edit in place):

| Mutator | Effect |
|---|---|
| `move_to(x, y)` | position |
| `fill(c)`, `fill_hex("#...")`, `fill_paint(p)` | fill |
| `stroke(c, width)`, `stroke_hex("#...", width)`, `stroke_paint(p, width)` | stroke |
| `alpha(a)` | layer opacity (0..1) |
| `scale_to(s)`, `rotate_to(deg)` | static transform |
| `start_at(t)`, `time(from, to)` | layer is visible from `t`; all tracks are in *layer-local* time (`t - from`) |
| `animate(prop, track)` | bind a track to a property |
| `add_fx(fx)` | shadow / glow / blur / backdrop blur (see §7) |
| `set_mask(mask)` | alpha mask (see §7) |
| `set_blend(blend)` | `.Normal`, `.Add`, `.Screen`, `.Multiply` |
| `set_text_anim(ta)` | per-unit text animator (see §5) |
| `enter_fade(d)`, `enter_rise(dy, d, ease)`, `enter_slide_x(dx, d, ease)`, `enter_slide_y(dy, d, ease)`, `enter_pop(from_scale, spring)`, `enter_spin(deg, d, ease)` | one-call entrances relative to the current base values |
| `exit_fade(at, d, ease)` | fade out starting at local time `at` |
| `loop_float(amp, period)`, `loop_breathe(amount, period)`, `loop_spin(turns, period)` | continuous loops |

> **Track semantics.** A single track bound to a property **replaces** the layer's base value.
> Several tracks on the same property compose as offsets from the base value:
> `value = base + Σ(track_i(t) − base)`, so `enter_fade()` followed by `exit_fade()`, or an entry
> slide plus `loop_float`, both play. When no track exists the base value is used. Tracks are in
> the layer's local time (after `start_at`), and hold the first/last key outside the keyed range.
> The `enter_*` / `exit_*` helpers read the base value, so
> `l.move_to(900, 360); l.enter_slide_x(120, 0.7, OUT_EXPO)` slides from x=1020 to 900.

## 4. Keyframes, easings and springs

```blood
let movement = blood_motion.track.Track.of([
    blood_motion.track.k(0.0, 40.0),
    blood_motion.track.ke(0.6, 0.0, blood_motion.ease.OUT_EXPO),
    blood_motion.track.k(1.2, -20.0),
])
card.animate(.Y, movement)
```

- `k(at, value)` — linear key; `ke(at, value, ease)` — the *outgoing* segment uses `ease`;
  `ks(at, value, spring)` — the outgoing segment follows a spring (next key's time is a hard stop).
- `spring_track(at, from, to, spring)` — bakes a spring into a dense 60 Hz track (deterministic).
- `Track.sample(track, t) -> f32`; `still(value)` for a constant track; `Track.push(key)`;
  `interpolate(t, t0, t1, v0, v1, ease)`; `map_range(t, in0, in1, out0, out1, ease)`.
- `ColorTrack.of([ck(at, colour), cke(at, colour, ease)])` for animated colours.

Easings (`blood_motion.ease.Ease`) — 32 presets: `Linear`, `Hold`, `In/Out/InOut` × `Sine`,
`Quad`, `Cubic`, `Quart`, `Quint`, `Expo`, `Circ`, `Back`, `Elastic`, `Bounce`. Constants such as
`blood_motion.ease.OUT_EXPO`, `IN_OUT_CUBIC`, `OUT_BACK` are shorthand, `by_name("ease-out-expo")`
parses names, `name_of(e)` is the canonical name. `apply(ease, t)` evaluates at clamped `t` in 0..1.

Springs (`blood_motion.ease.Spring { stiffness, damping, mass }`):

```blood
let bouncy = blood_motion.ease.BOUNCY     // 180 / 12 / 1 — visible overshoot
let snappy = blood_motion.ease.SNAPPY     // 260 / 26 / 1 — fast settle
let gentle = blood_motion.ease.GENTLE     // 80 / 18 / 1  — soft rise
let custom = blood_motion.ease.spring(200.0, 18.0, 1.0)
blood_motion.ease.spring_at(bouncy, 0.3)  // → ~1.2 (overshoot past rest)
```

## 5. Text and text animators

```blood
let title = blood_motion.layer.text("Introducing", 112.0, "black")   // font name from the FontBook
title.move_to(640.0, 540.0)
title.fill(blood_motion.color.hex("#1e1b4b"))
title.set_text_anim(blood_motion.api.anim_rise(0.035, 0.6, 46.0))    // stagger, duration, rise px
title.start_at(0.1)
sc.add(title)
```

A `TextAnim` (`blood_motion.layer.TextAnim`) is `{ unit, stagger, x, y, scale, rotate, opacity }`:
`unit` is `.Char`, `.Word` or `.Line`; each unit evaluates the same tracks at
`local_time - unit_index * stagger`. Build one from the presets in `blood_motion.api`:

| Preset | Signature |
|---|---|
| `anim_rise` | `(stagger, dur, dy)` — rise + fade per char |
| `anim_fade` | `(stagger, dur)` |
| `anim_pop` | `(stagger, from_scale, spring)` |
| `anim_typewriter` | `(stagger)` — instant per-char appearance |
| `anim_wave` | `(stagger, amp, period)` — looping bob |
| `anim_words_rise` | `(stagger, dur, dy)` — same as rise but per word |

Fonts are a `FontBook` (`blood_motion.layer.FontBook`): `FontBook.new()`, `fb.add(name, bytes)`
(needs `move bytes`), `fb.has(name)`. Each face is its own entry, e.g. `"bold"`, `"black"`,
`"regular"` — point them at whatever TrueType files you ship. `assets/fonts` also ships
`Lato-Italic.ttf` and `Lato-BoldItalic.ttf` for italic faces.

### Arabic

Arabic needs no switch: `blood_motion.layer.text("الرحلة في طلب العلم", 92.0, "amiri")` joins its letters,
places vowel marks with the font's own OpenType rules, and orders lines that mix Arabic, Latin and digits.
`assets/fonts` ships `Amiri-Regular.ttf` (OFL); see `examples/arabic`.

- The letters of a word are joined, so the smallest animated unit is a **word**: `.Char` gives one unit
  per Arabic word and one per Latin letter. The first unit is the rightmost word.
- `tracking` widens the gaps between Arabic words, not between letters.
- Builders that cut a string into letters themselves (arc text, scramble, split-flap, explode) are
  not meant for Arabic.

### Text measurement and wrapping

The renderer's exact metrics are exposed for word-colour splits, centred layouts and captions:

```blood
let size = blood_motion.layer.text_measure(fonts, "Do more", 112.0, "black", -2.0)   // { width, height }
let w = blood_motion.layer.text_width(fonts, "Do ", 112.0, "black", -2.0)            // single-line width
let two = blood_motion.layer.text_measure_leading(fonts, "one\ntwo", 48.0, "bold", 0.0, 1.2)
let lines = blood_motion.layer.text_wrap(fonts, "Muse can break it down", 64.0, "bold", 0.0, 520.0)
```

`text_measure` uses line height 1.12 and handles `\n`; `text_width` measures one line; unknown
font names measure as 0. `text_wrap` breaks at spaces to fit `max_width` and preserves existing
newlines (one entry per line).

More typography lives in [effects/typeanim/README.md](../effects/typeanim/README.md): 32 text
animators and builders (elastic / drop-in / swing / ripple per-char animators, gradient and
outline text, scramble, typewriter, split-flap, terminal, count-up, arc text, word colours,
underline reveal, 3D extrude), registered in `effects.typeanim.registry`.

## 6. Shapes and trim paths

```blood
let ring = blood_motion.layer.circle(150.0)
ring.move_to(640.0, 330.0)
ring.stroke(blood_motion.color.hex("#4f46e5"), 10.0)
ring.animate(.TrimEnd, blood_motion.track.Track.of([blood_motion.track.k(0.15, 0.0), blood_motion.track.ke(1.25, 1.0, blood_motion.ease.OUT_EXPO)]))
```

`TrimStart`, `TrimEnd`, `TrimOffset` take fractions 0..1 of the path length (flattened
approximation; the trimmed result is emitted as a polyline). `blood_motion.shapes.trim(d, a, b)`
and `path_length(d)` are the underlying helpers; `flatten(d, steps)` returns polylines.
`blood_motion.shapes.rect/circle/ellipse/star/polygon/path/line` produce `Shape` values whose
`path_d()` is the SVG string — usable inside masks too.

## 7. Masks, blend modes and layer effects

```blood
let m = blood_motion.layer.mask(blood_motion.shapes.rect(780.0, 60.0, 0.0))
m.x = 250.0
m.y = 430.0
m.anims = [blood_motion.layer.anim(.X, blood_motion.track.Track.of([blood_motion.track.k(0.35, 250.0), blood_motion.track.ke(1.1, 640.0, blood_motion.ease.OUT_EXPO)]))]
bar.set_mask(m)              // reveals the bar as the mask slides; m.feather softens, m.invert flips
```

Masks are rasterised into an alpha buffer and multiply the layer's alpha. `mask.x/y` are in the
layer's own coordinate space (before the layer's position/scale/rotation).

Layer effects (`blood_motion.layer.Fx`):

| Builder | Parameters | Implementation |
|---|---|---|
| `shadow(dx, dy, blur, opacity)` | px, px, radius, 0..1 | blurred tinted silhouette drawn underneath |
| `glow(radius, intensity)` | radius, 0..1 | blurred copy screened over the result |
| `blur_fx(radius)` | radius | Gaussian-like blur of the pass buffer (3 box passes) |
| `backdrop_blur(radius)` | radius | blurs everything already drawn behind the layer inside its painted silhouette, then draws the layer on top (frosted-glass card) |

Blend modes (`blood_motion.fx.Blend`): `.Normal`, `.Add`, `.Screen`, `.Multiply`.

The 45 pixel effects (blur, glitch, halftone, duotone, dissolve, bloom, mattes, …) live in
[effects/pixel/README.md](../effects/pixel/README.md); they attach through `sc.post`,
`layer.add_fx` or `PostFx.PixelTrack`. UI components (cards, toasts, browser/phone frames,
cursors, chat bubbles) live in [effects/uikit/README.md](../effects/uikit/README.md).

## 8. Timelines and transitions

```blood
let tl = blood_motion.timeline.Timeline.new(1280u64, 720u64, 60u64)
tl.add(shot_one)                            // shot length = scene.duration
tl.link(blood_motion.timeline.wipe(0.45, 0.0, 0.05))   // transition to the next shot
tl.add(shot_two)
tl.link(blood_motion.timeline.zoom(0.5, 0.3))
tl.add(shot_three)
tl.set_audio(plan)
```

Consecutive shots overlap by the transition duration, so total length =
`sum(durations) - sum(overlaps)`; `tl.duration()`, `tl.frame_count()`, `tl.schedule()` expose the
maths. Transitions (`blood_motion.timeline`):

| Builder | Kind | Notes |
|---|---|---|
| `fade(d)` | `.Fade` | cross-dissolve |
| `dip(d, color)` | `.DipToColor` | fade to colour, then in |
| `slide(d, angle, push)` | `.Slide` | outgoing slides out, incoming slides in |
| `wipe(d, angle, soft)` | `.Wipe` | directional reveal with soft edge |
| `zoom(d, amount)` | `.Zoom` | zoom-through dissolve |
| `blur(d, amount)` | `.Blur` | blur cross-dissolve |
| `flash(d, color)` | `.Flash` | cross-dissolve + flash peaking mid-transition |

Every transition has `duration` and `ease` (`Transition.with_ease(t, e)`).

39 named transitions and 19 reveal helpers are in
[effects/transitions/README.md](../effects/transitions/README.md) (`effects.transitions.registry.by_name(name, duration)`).
Complete pre-built ads (12 templates returning a `Scene` or `Timeline`) are in
[effects/templates/README.md](../effects/templates/README.md).

## 9. Audio and audio-reactive drivers

```blood
let plan = blood_motion.audio.AudioPlan.new()
plan.bed(55.0, -34.0)               // root_hz, level_db
plan.riser(1.95, 0.7, -16.0)        // hit time, lead seconds, level_db
plan.impact(1.95, 0.9, -8.0)        // at, pitch, level_db
plan.tick(0.55, 660.0, -0.3, -18.0) // at, freq_hz, pan (-1..1), level_db
tl.set_audio(plan)                  // rendered to WAV and muxed as AAC by the CLI
```

### Custom WAV / `effects.sound` soundtracks

Sound packs that render to a WAV buffer feed a scene or timeline directly with `set_wav` /
`track_wav`; the CLI muxes the bytes like any plan:

```blood
let tr = audio.sfx.Track.new(audio.ms_to_ns(4000.0), audio.SR)
effects.sound.music.drum_loop(mut tr, 0.0, 2u64, 123.0, -6.0)
effects.sound.registry.play(mut tr, "impact", 0.98, -6.0)
tl.set_wav(blood_motion.audio.track_wav(tr, -16.0, -1.5))   // mastered 48 kHz stereo WAV
// or a ready buffer: tl.set_wav(effects.sound.music.mini_track_wav(120.0, 1u64));
```

`sc.set_wav(wav)` does the same for a single `Scene`; `scene_wav(sc)` / `timeline_wav(tl)` return
the bytes and `has_audio` reports whether sound is attached. Setting a plan clears any WAV and
vice versa.

Analysis is frame-pure: `audio.analyze(wav, fps) -> Analysis` gives `waveform` (RMS per frame),
`bands` (8 FFT bands per frame, index = `frame * BANDS + band`), `onset` and `beats(threshold)`.
Bind them to any property with dense tracks:

```blood
let wav = blood_motion.audio.plan_wav(plan, 6.9) ?? Vec.with_capacity<u8>(0)
let an = blood_motion.audio.analyze(wav.view_of(), 60u64)
let pulse = blood_motion.audio.reactive_band(an, 1u64, 0.22, 1.0)   // scale 1.0 + 0.22 * band
ring.animate(.Scale, pulse)
```

`reactive_waveform(an, gain, base)` and `reactive_onset(an, gain, base)` work the same way.
Analysis frames are indexed from 0 of the analysed audio, so use them on layers that start at 0.

The 40 procedural cues, drum loops, chord pads, arpeggios and beat-grid importer are in
[effects/sound/README.md](../effects/sound/README.md). Caption parsing, burn-in styles, titles and
social formats are in [effects/captions/README.md](../effects/captions/README.md).

## 10. Choreography

The `Choreo` cursor sequences layers without your own timing bookkeeping:

```blood
let ch = blood_motion.api.choreo(scene)         // holds a Scene + a cursor
ch.play(title, 0.6)                              // starts layer at the cursor, advances 0.6 s
ch.overlap(0.2)                                  // rewind 0.2 s so the next block overlaps
ch.play(subtitle, 0.8)
ch.hold(0.3)
let sc = ch.finish(0.0)                          // duration = cursor; returns the scene
```

`ch.at(layer)` adds a layer at the current cursor without advancing; `ch.advance(secs)` moves it.

## 11. Registry

`blood_motion.registry` lists every named thing and resolves by name (case/separator-insensitive):

```blood
blood_motion.registry.effects()            // ["shadow", "glow", "blur", "vignette", "grain", "chroma", "frameGlow"]
blood_motion.registry.transitions()        // ["fade", "dip", "slide", "wipe", "zoom", "blur", "flash"]
blood_motion.registry.text_animators()     // ["rise", "fade", "pop", "typewriter", "wave", "wordsRise"]
blood_motion.registry.easings()            // 32 names
blood_motion.registry.springs()            // ["bouncy", "snappy", "gentle"]
blood_motion.registry.effect_by_name("glow", 24.0)        // -> Option<Fx>
blood_motion.registry.transition_by_name("wipe", 0.4, 0.0)
blood_motion.registry.text_animator_by_name("pop", 0.03)
blood_motion.registry.post_by_name("vignette", 0.3)
```

Package registries resolve their own catalogs (all case/separator-insensitive):
`effects.backgrounds.registry.build(name, params)`, `effects.transitions.registry.by_name(name, dur)`,
`effects.icons.registry.build(name, size, color, weight)`, `effects.typeanim.registry.animator_by_name(name, stagger)`, `effects.pixel.registry.op_by_name(name, param)`,
`effects.motion.registry.particle_by_name(name, preset)`, `effects.sound.registry.play(tr, name, at, gain)`,
`effects.dataviz.registry.names()`, `effects.templates.registry.build(name, props)`.

## 12. CLI (`blood_motion_cli.app`)

```blood
blood_motion_cli.app.run(args, scene, fonts)            // single scene
blood_motion_cli.app.run_timeline(args, timeline, fonts) // multi-shot timeline
```

| Command | Flags | Output |
|---|---|---|
| `render` (default) | `--out`, `--fps`, `--size WxH`, `--crf`, `--preset draft/high/master`, `--workers`, `--from`, `--to`, `--muted`, `--media-cache <dir>` | H.264/AAC MP4 (frames streamed to ffmpeg; audio muxed in a second pass) |
| `still` | `--at <seconds>`, `--out` | PNG |
| `audio` | `--out` | WAV of the audio plan |
| `frames` | `--out-dir <dir>`, `--every <n>`, `--fps`, `--size`, `--from`, `--to` | PNG sequence (`frame_00000.png`, ...) |
| `gif` | `--out`, `--gif-fps`, `--gif-width`, `--fps`, `--size`, `--from`, `--to` | animated GIF via ffmpeg palettegen/paletteuse |
| `webm` | `--out`, `--preset draft/high/master`, `--crf`, `--fps`, `--size`, `--from`, `--to`, `--muted` | VP9 WebM (+ Opus audio when present) |
| `pack` | `--out-dir`, `--formats 16:9,1:1,9:16,4:5`, `--kind mp4/still/gif/webm/frames`, `--scale`, `--preset`, `--at` | one adapted output per format |
| `preview` | `--port <n>`, `--name <label>`, `--at <s>`, `--render-out <mp4>`, `--thumb-width <px>`, `--no-thumbs`, `--entry <module>` | Local Studio preview server on `127.0.0.1` (timeline scrubber, thumbnails, audio strip, MP4 button) — see [preview.md](preview.md) |

`--size`/`--fps` override the composition's own values (a size change wraps the layer stack in a
centred, aspect-preserved group; media layers render at the composition's native frame size).
Quality presets: `draft` = CRF 28 / veryfast, `high` = CRF 18 / medium, `master` = CRF 12 / slow.
Run with `blood run <package>.main -- <command> <flags>`. See
[effects/captions/README.md](../effects/captions/README.md) for captions, formats and the export
pack.

`--media-cache <dir>` names the folder where video layers cache decoded frames. Scenes read it
with `blood_motion_cli.app.media_cache_dir(args)`, which resolves the flag first, then
`$BLOOD_MEDIA_CACHE`, then `/tmp/blood-motion-media-cache`. Each clip gets a deterministic folder
`clip_<hash>/` (hash of source path + decode size + fps) holding `frame_000000.rgba`,
`frame_000001.rgba`, ... and `count.txt`; re-renders reuse the cache.

## 13. Media layers (images and video)

Image and video layers are ordinary `Layer` values: they take `x`/`y`, `scale`, `rotate`,
`opacity`, keyframe tracks, `start_at`, masks, blend modes and every per-layer fx (shadow, glow,
blur, pixel fx). The engine stays pure — decoding PNG/JPEG happens in `blood_motion.media`
(via `pkg/image`, `caps: []`), and video frames are decoded ahead of time by the host.

```blood
// Pure engine: decode bytes, or build from an RGBA raster
let raster = blood_motion.media.decode(png_bytes) ?? blood_motion.media.empty()
let img = blood_motion.layer.image(raster)            // box defaults to the image size
img.move_to(640.0, 360.0)
img.size(480.0, 320.0)                                // destination box (centre = x/y)
img.fit(.Cover)                                       // .Cover | .Contain | .Fill
img.corner(28.0)                                      // rounded-corner mask (local px)
img.grade(blood_motion.media.Grade.warm())            // brightness/contrast/saturation/temperature
img.rotate_to(-3.0)
img.add_fx(blood_motion.layer.shadow(0.0, 20.0, 40.0, 0.35))
img.enter_pop(0.9, blood_motion.ease.SNAPPY)
sc.add(img)

// Video: pre-decoded clip (frames at `fps`), frame chosen by layer-local time
let clip = blood_motion.media.Clip.new(frames, 30.0)
clip.with_timing(0.4, 2.4, 0.2, 1.5, true)           // trim_start, trim_end, offset, speed, looping
let vid = blood_motion.layer.video(clip)
vid.size(460.0, 260.0); vid.corner(26.0); vid.fit(.Cover); vid.start_at(0.5)
sc.add(vid)
```

Host package `effects.media` (caps: Fs, Process, Stdio, Env) loads files and decodes mp4:

```blood
let still = effects.media.image.load("assets/media/still.jpg")           // Raster
let img   = effects.media.image.layer_fit("assets/media/still.jpg", 480.0, 320.0, .Cover)
let cache = blood_motion_cli.app.media_cache_dir(args)
let opts  = effects.media.video.VideoOptions { w: 640u64, h: 360u64, fps: 30u64, looping: true }
let clip  = effects.media.video.decode("assets/media/clip.mp4", cache, opts)   // ffmpeg → frame cache → Clip
let vid   = effects.media.video.layer("assets/media/clip.mp4", cache, opts)
```

Pure still helpers in `blood_motion.media`:

| Helper | Signature | Notes |
|---|---|---|
| `thumbnail` | `(raster, w, h)` | cover-fit preview |
| `cover_fit` / `contain_fit` / `scaled` | `(raster, w, h)` | resample into a box |
| `crop` | `(raster, x, y, w, h)` | copy a rectangle (out of bounds = transparent) |
| `scrim` | `(raster, c0, c1, angle_deg, strength)` | linear gradient scrim over the media (90° = top→bottom) |
| `apply_grade` | `(raster, Grade)` | bake a grade into the pixels |
| `decode` / `encode_png` / `encode_jpeg` | `(bytes)` / `(raster[, quality])` | PNG/JPEG via `pkg/image` |

`Grade` presets: `Grade.neutral()`, `.warm()`, `.cool()`, `.mono()`, `.vivid()`, `.faded()`.
`effects.media.stills` adds file helpers: `save_png`, `save_jpeg`, `thumbnail_file`,
`crop_file`, `cover_file`.

`clip_frame(clip, lt)` returns the frame index at layer-local time `lt` (or `.None` outside the
clip window); `Clip.source_duration`, `.end_time` and `.play_duration` expose the timing maths.
Because frames live in the layer value, cloning a scene copies its clips — keep clips short or
decode at a modest size.

## 14. Gotchas

- **Tracks replace base values**, they do not add. Use the layer-base-aware helpers (`enter_*`,
  `exit_*`, `loop_*`) or `loop_float`/`loop_breathe` to stay relative.
- **Track time is layer-local**: with `start_at(1.0)`, a key at `0.0` fires at 1.0 s.
  Do not add another offset to the track.
- **Tracks hold** their first value before the first key. To have a layer invisible before its
  entrance, use `start_at(t)` (the layer is not emitted before `from`).
- **Text `align`** centres lines inside the block; `anchor` decides where the block sits relative
  to `(x, y)`.
- **A layer with a shadow/glow/blur/mask/blend is a separate raster pass**; plain layers in a row
  share one pass. Many full-frame blurred passes are the slow case (~0.1–0.3 s per frame at 720p).
- **Media layers** are always their own raster pass (bilinear resample per frame). `--size` group
  scaling does not rescale media layers — render media compositions at their native size.
- **Video layers need their host decode step**: the pure engine never reads files; run
  `effects.media.video.decode` (or pass a `Clip` of decoded frames) before rendering. Frame
  selection is a pure function of layer-local time, so parallel renders and stills agree.
- **`?` in `main`** after `provide { std.tasks.PoolTasks } { ... ? }`.
- **Namespaces**: an example package named `examples.foo` puts its `main` in namespace
  `examples.foo` so `blood run examples.foo.main` resolves (`<namespace>.<fn>`).
