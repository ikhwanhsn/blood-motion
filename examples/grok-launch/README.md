# examples/grok-launch — the ~40 s "Grok 4.8" concept launch film

A 39.95 s, 1280×720 @ 60 fps concept launch film for **Grok 4.8**, built in Blood Motion in the
visual language of the Muse reference ad (`examples/muse`): a lavender dot-matrix field (with a
bolder dark navy variant), kinetic type, UI cards, an icon orbit, benchmark dataviz, a chat UI
demo with karaoke captions, particles, the reference transitions (zoom-blur, collapse-to-dot,
flash-white, white-bloom, blur-white dissolve) and a squiggle logo end card.

> **Unofficial / concept.** Grok 4.8 had not been officially announced by xAI/SpaceXSI when this
> film was made. Every number on screen is from public reporting and leaks (a ~2.5 trillion
> parameter model named 14 Sept 2026; tipped launch 29 December 2026; a leaked Artificial Analysis
> score of ~60 vs Gemini Neon ~59, with Sonnet 5.6 tipped close behind; #1 on CursorBench 4.1;
> lower cost per task). A persistent footer on every shot reads
> `concept film · unofficial · figures from public leaks`.

```
blood run examples.grok_launch.main -- render --out demos/grok-launch.mp4     # 39.95 s, H.264 + AAC
blood run examples.grok_launch.main -- still  --at 6.6 --out frame.png        # any frame
blood run examples.grok_launch.main -- audio  --out grok-launch.wav           # soundtrack WAV
blood test examples/grok-launch                                              # 3 tests
python3 examples/grok-launch/tools/make_sheet.py --video demos/grok-launch.mp4 \
    --out demos/grok-launch-contact-sheet.png                                # 24-frame labelled sheet
```

The committed demo is [`demos/grok-launch.mp4`](../../demos/grok-launch.mp4) with its labelled
[contact sheet](../../demos/grok-launch-contact-sheet.png); copies live under
`renders/grok-launch/`.

## Files

| File | Contents |
|---|---|
| `main.blood` | `timeline(fonts)` — the 10 shots in order with their transitions, `set_wav` audio, CLI entry |
| `common.blood` | palette, lavender `light_scene` + navy `dark_scene` fields, glow discs, persistent footer, heading, card/pill/icon-disc helpers |
| `shots_a.blood` | S01 cold open, S02 date, S03 title reveal, S04 2.5T counter |
| `shots_b.blood` | S05 benchmark bars, S06 dark stat cards, S07 chat demo + karaoke captions |
| `shots_c.blood` | S08 feature cards, S09 CTA + cursor click, S10 logo end card + fade to black |
| `audio.blood` | 123 BPM soundtrack: `mini_track_audio` bed (intro/build/drop/outro, 5 bars each) + per-cut cues |
| `grok_tests.blood` | timeline length/start list, non-silent WAV, deterministic non-blank frames |
| `tools/make_sheet.py` | extracts 24 labelled moments from the MP4 into the contact sheet |

## Beat sheet (123 BPM, 1 beat = 0.4878 s)

| Shot | Span (s) | On screen | How it is built |
|---|---|---|---|
| S01 | 0.00–2.71 | **Cold open**: dark navy dot lattice, pulsing core with expanding rings and a sparkle burst, "The next frontier model / is almost here." | `common.dark_scene` (`effects.backgrounds.dot_grid`, MIDNIGHT palette) + `common.glow` discs; `effects.motion.sparkle` burst; `enter_pop` core; `blood_motion.api.anim_rise` per-char text; `effects.typeanim.gradient_text` on the second line |
| S02 | 2.71–5.05 | **December 29, 2026**: overline, "December" word rise, giant "29, 2026" char rise, indigo highlight swipe behind "29", "Grok 4.8 · tipped to launch today", sparkle accents | `common.light_scene` (`effects.backgrounds.dot_matrix`, LAVENDER palette); `Layer.text_measure` / `text_width` for the highlight box; `enter_pop` swipe; `anim_rise`; `effects.icons.icons` sparkles |
| S03 | 5.05–8.75 | **GROK 4.8 title reveal**: glowing gradient wordmark on navy, orbit of 8 app marks, "by xAI · tipped launch December 29, 2026", "reported 2.5T parameters" pill | `text_width` split layout; white `text` + `gradient_text` with `glow` fx; `effects.icons.orbit.orbit_marks` + `loop_spin`; `enter_pop` springs |
| S04 | 8.75–12.45 | **2.5T parameters**: "REPORTED PARAMETER COUNT", 2.5T count-up, 25 dots popping in (0.1T each), "trillion parameters", "≈ 2,500,000,000,000 parameters · reported 14 Sept 2026", "unconfirmed · public leaks" pill | `effects.dataviz.counters.counter` (decimals 1, suffix T, 200 px); `enter_pop` dot row; `anim_rise`; `common.pill` |
| S05 | 12.45–17.11 | **Leaked Artificial Analysis score**: headline, white chart card, horizontal bars ~60 (Grok 4.8) vs ~59 (Gemini Neon), footnote "Sonnet 5.6 tipped close behind", "not an official score" tag | `effects.dataviz.bars.bar_chart_h` (prefix "~", max 70, stagger 0.2) inside `common.card`; `common.heading`; `pill` |
| S06 | 17.11–20.77 | **Why it matters**: two dark glass stat cards — "#1 CursorBench 4.1" and "Lower cost per task" — with icon discs and glow | `common.dark_scene`; `common.icon_disc` (`effects.icons.icons`); `gradient_text` numerals; `effects.uikit.motion.pop_box` spring entrances |
| S07 | 20.77–25.47 | **Chat demo**: white chat window, "Grok 4.8" header + concept badge, user prompt bubble, typing indicator, streaming 3-day Kyoto answer, karaoke caption bar over it | `effects.uikit.chat.chat_bubble`, `typing_indicator`; `motion.slide_box` / `pop_box`; `api.anim_typewriter` per-char answer; `effects.typeanim.karaoke_captions` (word-synced accent pill) |
| S08 | 25.47–30.17 | **Three feature cards**: "2.5T scale", "Lower cost", "#1 CursorBench" with icon discs and body copy | three `feature_card` groups (`common.card` + `icon_disc` + text), `effects.uikit.motion.pop_box` staggered 0.26 / 0.42 / 0.58 |
| S09 | 30.17–32.95 | **CTA**: "Tipped to launch today." (gradient "today."), disclaimer subline, gradient CTA button, cursor glides in and clicks with a ripple + particle burst | `gradient_text`; `anim_rise`; `effects.uikit.buttons.cta_button`; `effects.uikit.cursor.cursor_arrow` on X/Y tracks; expanding stroke ring; `effects.motion.click_burst` |
| S10 | 32.95–39.95 | **Logo end card**: gradient tile with white squiggle mark, breathing ring, "GROK 4.8" wordmark, "The next frontier model.", date line, fade to black 39.0–39.85 | `effects.icons.squiggle.squiggle("loop", …)` in a gradient tile; `glow` discs; `loop_breathe`; `gradient_text`; black overlay with `IN_OUT_SINE` opacity |

## Transitions (timeline links)

| Between | Transition | Overlap |
|---|---|---|
| S01 → S02 | `zoom-blur-out` | 0.22 s |
| S02 → S03 | `collapse-to-dot` | 0.10 s |
| S03 → S04 | `flash-white` | 0.20 s |
| S04 → S05 | `push-left` | 0.20 s |
| S05 → S06 | `zoom-blur-out` | 0.22 s |
| S06 → S07 | `blur-white-dissolve` | 0.24 s |
| S07 → S08 | `push-left` | 0.18 s |
| S08 → S09 | `white-bloom` | 0.18 s |
| S09 → S10 | `blur-dissolve` | 0.14 s |

Sum of shot durations = 41.63 s minus 1.68 s of transition overlap = **39.95 s**.

## Sound

`audio.blood` builds one 39.96 s stereo track:

- **Bed** — `effects.sound.music.mini_track_audio(tr, 0, 123, 5, -7)` — five-bar sections: intro
  (0–9.76), build (9.76–19.51), drop (19.51–29.27, full drum loop + pad + arp) and outro
  (29.27–39.02), which lines up with cold open/title → params → chat/features → CTA/end card.
- **Cues** — `effects.sound.cues` / `registry.play` on every cut and beat: impacts + reverse
  whooshes on the cuts, a riser into the title reveal, bell + sparkle chimes on the wordmark and
  dots, data ticks through the parameter counter and bar growth, card pops on S06/S08, key clicks,
  a notification ping and karaoke ticks in the chat demo, a click + success chord on the CTA, and a
  sub boom + closing chord into the fade to black.
- Mastered by `blood_motion.audio.track_wav(tr, -16.0, -1.5)` (≈ −16 LUFS, peaks at −1.5 dBFS, no
  clipping) and muxed as AAC by the CLI.

## Tests

`blood test examples/grok-launch` (3 tests):

1. the timeline has 10 shots, totals 39.95 s and each shot starts at its planned time;
2. the soundtrack WAV is non-silent and ≥ 39 s of 48 kHz stereo PCM;
3. ten frames (one per shot) render deterministically and are not blank.

The CLI render path is verified directly:

```sh
blood run examples.grok_launch.main -- render --from 0 --to 1 --out /tmp/smoke.mp4   # smoke render
blood run examples.grok_launch.main -- render --out demos/grok-launch.mp4            # full film (~2.6 min on 4 cores, 2397 frames)
```
