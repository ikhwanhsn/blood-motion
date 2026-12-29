# effects/captions — captions, titles, social formats & export pack

Deterministic caption pipeline on top of the Wave-1 layer model: parse SRT / WebVTT /
plain-text-with-timestamps into a caption model with word timings, burn in five caption styles,
build animated titles (lower third, name strap, chapter title, ticker tape), and re-frame a 16:9
scene to social formats with safe zones. Pure (`caps: []`, no host access, no wall clock, no
unseeded RNG). Depends on `blood_motion` and `effects.typeanim` (for the TikTok word pop).

```blood
let caps = effects.captions.parse.parse(srt_text)                 // auto-detects SRT / VTT / plain
let fmt  = effects.captions.format.widescreen()                   // or by_name("9:16")
let th   = effects.captions.theme.dark()
let sc   = blood_motion.scene.scene(fmt.w, fmt.h, 30u64, caps.duration())

for l in effects.captions.render.render(caps, fonts, fmt, .Karaoke, "bold", 0.0, th).view_of() {
    sc.add(l.clone())
}
```

## 1. Caption model (`caption.blood`)

| Type | Fields |
|---|---|
| `Word` | `text: str`, `start: f32`, `end: f32` |
| `Cue` | `index: u64`, `start: f32`, `end: f32`, `text: str`, `words: Vec<Word>` |
| `Captions` | `cues: Vec<Cue>` |

Helpers: `captions()`, `Captions.push(cue)`, `Captions.len()`, `Captions.duration()`,
`Cue.duration()`, `with_word_timings(cue)` (derives word timings proportionally to word length),
`words_of(cue)`, `normalized(caps)`, `active_cue(caps, t)`, `split_ws(text)`, `kind`.

## 2. Parsers

| File | Entry | Input |
|---|---|---|
| `parse_srt.blood` | `parse(text)` | `index / start --> end / text`, `hh:mm:ss,mmm` (comma or dot) |
| `parse_vtt.blood` | `parse(text)` | `WEBVTT`, NOTE blocks, cue settings after the end time, `<c>`/`<v>` tags, inline word timestamps `<00:00:01.250>` |
| `parse_plain.blood` | `parse(text)` | `[00:00.00] word`, `00:01.25 word`, `[00:01.00-00:03.00] a phrase` |
| `parse.blood` | `parse`, `parse_srt`, `parse_vtt`, `parse_plain` | auto-detect: `WEBVTT` → VTT, `-->` → SRT, otherwise plain |

Cues without word-level timestamps get deterministic word timings spread proportionally over the
cue duration; VTT inline timestamps keep their exact starts and distribute words that share a
start evenly up to the next timestamp.

## 3. Burn-in caption styles (`render.blood`)

`render(caps, fonts, format, style, font, px, theme)` returns `Vec<Layer>`; `px <= 0` uses
`default_px(format, style)`. `render_with` takes an explicit size, `add_to_scene` appends layers
directly, `style_by_name("karaoke" | "word-pop" | "tiktok-center" | "boxed" | "lower-third-bar")`
resolves aliases. Every style wraps to the format's caption safe band (`caption_rect(format)`)
and animates on cue/word timings in layer-local time.

| Style | File | Visual |
|---|---|---|
| `Style.LowerThirdBar` | `caption_bar.blood` | rounded dark bar, accent tab, cue progress underline, wrapped text sliding up and fading out |
| `Style.Karaoke` | `caption_karaoke.blood` | dim base words in the bar + accent highlight pill and ink text lighting on each word's start/end |
| `Style.WordPop` | `caption_word_pop.blood` | words scale in with a spring on their own timestamp; the active word is accent-tinted |
| `Style.TikTokCenter` | `caption_tiktok.blood` | one big bold word at a time centred in the title safe area, dark outline copy behind, accent underline, `typeanim.anim_elastic` per-char pop |
| `Style.Boxed` | `caption_boxed.blood` | each word in a rounded box popping in on its timestamp; active word flips to accent |

Themes (`theme.blood`): `dark()`, `light()`, `bold()`, `warm()`, `with_bg(theme, rgba)`.

## 4. Titles & lower thirds

All builders return `Vec<Layer>` positioned in the format's safe zones and animated over
`(at, dur)`.

| Builder | Signature |
|---|---|
| `lower_third.render` | `(fonts, name, role, format, at, dur, font, theme)` — card with accent tab, name + role sliding in bottom-left |
| `name_strap.render` | `(fonts, name, title, initials, format, at, dur, font, theme)` — single-line pill with circular initials badge |
| `chapter_title.render` | `(fonts, number, title, subtitle, format, at, dur, font, theme)` — eyebrow, rising title, subtitle, drawing accent line, centred in title safe |
| `ticker_tape.render` | `(fonts, items, format, y_frac, speed, at, dur, font, theme)` — seamless right-to-left scrolling band with deterministic copy count |

## 5. Formats, safe zones & adaptation (`format.blood`)

| Format | Size | Title safe | Caption band |
|---|---|---|---|
| `widescreen()` / "16:9" | 1920×1080 | 5% all round | 140 px sides, 70 px bottom, 220 px band |
| `square()` / "1:1" | 1080×1080 | 6% all round | 64 px sides, 80 px bottom, 240 px band |
| `vertical()` / "9:16" | 1080×1920 | 7% sides, 8% top, 22% bottom (platform UI) | 64 px sides, 330 px bottom, 360 px band |
| `portrait()` / "4:5" | 1080×1350 | 6% sides, 6% top, 12% bottom | 64 px sides, 200 px bottom, 300 px band |

- `by_name("wide" | "square" | "story" | "tiktok" | "portrait" | ...)`
- `scaled(format, factor)` — even-pixel scaled format (used by `pack --scale`)
- `safe_rect(format)`, `action_rect(format)`, `caption_rect(format)`
- `adapt_scene(scene, format)` — contain-fit, centred; `adapt_scene_cover` fills and crops;
  `adapt_timeline(timeline, format)` preserves shots and transitions
- `render_to_formats(scene, fonts, frame)` — render one frame at all four formats

## 6. CLI export pack (`blood_motion_cli`)

New commands alongside `render` / `still` / `audio` (all take `--workers`, `--fps`, `--size`,
`--from`, `--to` where meaningful):

```sh
# MP4 with CRF presets: draft (crf 28, veryfast), high (crf 18, medium), master (crf 12, slow)
blood run examples.captions.main -- demo render --preset draft --out out.mp4
blood run examples.captions.main -- demo render --preset master --out master.mp4

# PNG sequence: frame_00000.png, frame_00003.png ... (--every N)
blood run examples.captions.main -- demo frames --fps 30 --every 6 --out-dir renders/frames

# Animated GIF via ffmpeg palettegen/paletteuse (--gif-fps, --gif-width)
blood run examples.captions.main -- demo gif --fps 30 --gif-fps 15 --gif-width 480 --out demo.gif

# WebM (VP9 + Opus when the scene has audio)
blood run examples.captions.main -- demo webm --preset high --out demo.webm

# Render one composition to several social sizes in one call
blood run examples.captions.main -- demo pack --out-dir renders/pack \
    --formats 16:9,1:1,9:16,4:5 --kind mp4 --preset high
# pack kinds: mp4 | still | gif | webm | frames; --at <s> for stills; --scale <factor>
# outputs: pack-16x9.mp4, pack-1x1.mp4, pack-9x16.mp4, pack-4x5.mp4
```

`pack` adapts the source timeline to each format with `format.adapt_timeline` (centred,
aspect-preserved) before encoding. `cli/pipeline.blood` owns re-framing, raw-frame streaming to
ffmpeg and PNG writing; `cli/app.blood` owns argument parsing and orchestration.

## Demo (`examples/captions/`)

```sh
export PATH="$HOME/.blood/bin:$PATH"
blood run examples.captions.main -- still --at 1.6 --out renders/BLMO-19/styles.png
blood run examples.captions.main -- still --at 0.9 --out renders/BLMO-19/formats.png formats
blood run examples.captions.main -- still --at 1.4 --out renders/BLMO-19/titles.png titles
blood run examples.captions.main -- demo render --fps 30 --muted --out renders/BLMO-19/demo.mp4
```

Committed renders: `renders/BLMO-19/styles.png` (five caption styles), `formats.png` (four-format
comparison sheet), `titles.png` (lower third, name strap, chapter title, ticker tape),
`demo.mp4` + `demo-frame.png` (the SRT captioned short scene).

## Tests

`blood test effects/captions` covers timestamp parsing, SRT/VTT/plain parsing, derived word
timings, wrapping and word-box layout, format aliases/safe zones, `adapt_scene` recentring,
`adapt_timeline`, all five styles rendering bright glyph pixels, karaoke active-word windows,
titles/ticker geometry, and the registry. `cli/app_tests.blood` adds an export smoke test for
`frames` (PNG sequence), `gif` (palette), `webm` (VP9) and `pack` (16:9 + 9:16 stills).

## Notes / limitations

- Text measurement uses the FontBook when the face is loaded and falls back to a deterministic
  estimate otherwise; strings are ASCII-indexed like the rest of the repo.
- Caption reflow is greedy word wrapping; long single words are allowed to overflow the bar
  rather than hyphenating.
- `adapt_scene` scales the whole layer stack; for social-specific composition, add captions and
  titles after adapting (use `caption_rect(vertical())` and `default_px` on the target format).
