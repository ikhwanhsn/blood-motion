# effects/typeanim — advanced typography pack

32 deterministic text animators and text builders on top of the Wave-1 text layer. Pure
(`caps: []`), no wall-clock, no unseeded randomness. Registered names live in
`effects.typeanim.registry.names()`; animators also resolve via
`effects.typeanim.registry.animator_by_name(name, stagger)`.

```blood
import effects.typeanim
```

## Text animators (return `blood_motion.layer.TextAnim`, use with `layer.set_text_anim`)

| Name | Signature | What it does |
|---|---|---|
| `anim_elastic` | `(stagger, from_scale, spring)` | Per-char scale spring from `from_scale` to 1 with a fade-in. |
| `anim_back_out` | `(stagger, dy, dur)` | Per-char rise + scale with an OUT_BACK overshoot. |
| `anim_drop_in` | `(stagger, drop, dur)` | Per-char drop from `drop` px above with OUT_BOUNCE and a slight spin. |
| `anim_swing_in` | `(stagger, deg, dur)` | Per-char hinge swing from `deg` to upright with a fade. |
| `anim_ripple` | `(stagger, amp, period, duration)` | Looping per-char sine ripple (`amp` px, `period` s) for `duration` s. |
| `anim_word_pop` | `(stagger, from_scale, spring)` | Per-word scale spring (word-by-word scale springs). |

## Text builders (return `Vec<blood_motion.layer.Layer>`, centred on the origin unless noted)

Builders that use masks take absolute frame coordinates `(cx, cy)` because the engine evaluates
masks in frame space. The helpers measure text through the supplied `FontBook` and fall back to
a deterministic estimate when the face is not loaded. Strings are treated as ASCII for indexing.

| Name | Signature | What it does |
|---|---|---|
| `arc_text` | `(fonts, content, px, font, radius, sweep_deg, fill, stagger)` | Glyphs laid on a circular arc (`sweep_deg` 360 = full circle), popping in per char. |
| `vertical_text` | `(fonts, content, px, font, fill, gap, stagger)` | Glyphs stacked top-to-bottom, sliding in with a stagger. |
| `tracking_in` | `(fonts, content, px, font, fill, spread, stagger)` | Letter-spacing animation: starts `spread` px wide per side and tightens to natural spacing. |
| `tracking_out` | `(fonts, content, px, font, fill, spread, stagger)` | Letter-spacing animation: starts tight and spreads outward to natural spacing. |
| `word_colors` | `(fonts, content, px, font, c0, c1, c2, stagger, at)` | Word-by-word colour reveal cycling three palette colours, each word rising in. |
| `underline_reveal` | `(fonts, content, px, font, fill, line, stagger, at)` | Per-word underline reveal: word rises, underline draws left-to-right. |
| `box_reveal` | `(fonts, content, px, font, fill, stroke, width, stagger, at)` | Per-word rounded outline box pops around each word in turn. |
| `extrude3d` | `(content, px, font, depth, dx, dy, face, side, at)` | Pseudo-3D text: `depth` shaded offset copies under a spring-popping front face. |
| `long_shadow_text` | `(content, px, font, face, shadow, copies, dx, dy)` | Flat long-shadow text: diagonal stack of copies behind a front face sliding in. |
| `font_swap` | `(content, px, font_a, font_b, fill, at, interval, swaps)` | Mid-word font swap flicker toggling `font_a`/`font_b` on Hold keys, ending on B. |
| `selection_sweep` | `(fonts, content, px, font, ink, hi_ink, hi, cx, cy, at, dur)` | Selection highlight sweeps left-to-right behind the text, flipping glyphs to `hi_ink`. |
| `masked_slide_up` | `(fonts, content, px, font, fill, cx, cy, at, stagger, dur)` | Masked slide-up word reveal: each word rises through a clipping window. |
| `gradient_text` | `(content, px, font, from, to, angle)` — returns `Layer` | Gradient-fill text layer. |
| `gradient_wipe` | `(fonts, content, px, font, pre, from, to, angle, cx, cy, at, dur)` | Wipes text fill from `pre` colour to the gradient left-to-right. |
| `shimmer_text` | `(fonts, content, px, font, base, sheen, cx, cy, at, period)` | Slanted sheen band sweeps across glyphs on a loop (3 cycles of `period`). |
| `scramble_text` | `(fonts, content, px, font, fill, at, dur, steps, seed)` | Decode/scramble glyph reveal: deterministic hash-scrambled frames resolving to the text. |
| `outline_text` | `(content, px, font, line, width, fill, at)` | Stroke-only outline fades in, then a solid fill layer fades in over it. |
| `text_mask` | `(content, px, font, a, b, field, cx, cy, at, period)` | Text-as-mask look: gradient glyphs with a screened brighter colour field sweeping inside. |
| `typewriter_caret` | `(fonts, content, px, font, fill, cursor, at, cps)` | Types the text per character (`cps` chars/s) with a blinking block caret. |
| `terminal` | `(fonts, command, output, px, font, panel_w, panel_h, bg, fg, accent, at, cps)` | Terminal window: title bar + dots, `$` prompt, typed command, blinking block cursor, delayed output line. |
| `form_field` | `(fonts, label, value, px, font, w, h, bg, border, ink, accent, at, cps)` | Cursor-typing for form fields: label, box, typed value, blinking caret, underline drawn after typing. |
| `karaoke_captions` | `(fonts, content, px, font, bar_w, bar_h, bg, fg, hi, hi_ink, at, per_word)` | Caption bar with word-synced karaoke highlight pill (`per_word` s per word). |
| `split_flap` | `(fonts, content, px, font, cell_w, cell_h, tile, ink, at, steps, step)` | Split-flap departure board: tiled cells, deterministic scrambled glyph flips, snap to final letter. |
| `numbered_list` | `(fonts, items, px, font, fill, accent, stagger, at)` | Numbered list reveal (newline-separated items) with accent number badges popping in. |
| `count_up` | `(prefix, suffix, from, to, px, font, fill, at, dur, steps)` | Count-up numerals with Hold-keyed eased frames (`steps` discrete values) and a spring pop on the final value. |
| `drop_cap` | `(fonts, content, body_px, font, big_px, fill, accent, at)` | Editorial drop-cap lockup: enlarged accent first glyph beside a multiline body block. |

## Demo

`examples/typeanim/` builds two 4×4 labelled contact sheets (1280×832) covering all 32 names and a
timeline that wipes from sheet A to sheet B (7.6 s @ 30 fps):

```sh
export PATH="$HOME/.blood/bin:$PATH"
blood run examples.typeanim.main -- still --at 3.2 --out renders/typeanim/sheet-a.png
blood run examples.typeanim.main -- still --at 3.2 --out renders/typeanim/sheet-b.png sheet-b
blood run examples.typeanim.main -- render --fps 30 --muted --out renders/typeanim/gallery.mp4 mp4
```

Committed renders: `renders/typeanim/sheet-a.png`, `sheet-b.png`, `sheet-a-mid.png`,
`sheet-b-mid.png`, `gallery.mp4`.

## Notes / limitations

- Masks (`selection_sweep`, `masked_slide_up`, `gradient_wipe`, `shimmer_text`, `text_mask`) are
  evaluated in frame coordinates; pass the absolute centre.
- `font_swap` accepts any two faces; pass the same `FontBook` names used by the scene.
- Multi-byte UTF-8 is not supported by `common.pick`; builders assume ASCII content.
- `count_up` powers `text_mask`, `shimmer_text` etc. from the same seeded hash in `common.blood`;
  no engine RNG is used.
