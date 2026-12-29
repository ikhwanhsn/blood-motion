# examples/muse — the 34.4 s "Muse" ad rebuilt in Blood Motion

A shot-by-shot Blood Motion reconstruction of the 34.4 s, 1280×720 @ 60 fps Meta "Muse"
product film: **23 shots**, hard cuts on the 123 BPM beat grid, the reference's four bespoke
transitions, the lavender dot-matrix field, kinetic type, split-screen UI, the social hub,
schedule picker, budget slider, orbit hub, glyph halo and squiggle logo end card, plus a
procedural soundtrack built from the Wave-1 `AudioPlan`.

```
blood run examples.muse.main -- render --out demos/muse-rebuild.mp4    # 34.4 s, H.264 + AAC
blood run examples.muse.main -- still  --at 8.8 --out frame.png
blood run examples.muse.main -- audio  --out track.wav
blood test examples/muse                                             # 3 tests
```

The committed demo is [`demos/muse-rebuild.mp4`](../../demos/muse-rebuild.mp4), with a labelled
[contact sheet](../../demos/muse-rebuild-contact-sheet.png) and a
[reference-vs-rebuild comparison](../../demos/muse-side-by-side.png).

## Files

| File | Contents |
|---|---|
| `main.blood` | `timeline()` — all 23 shots in order with the reference transitions; CLI entry |
| `common.blood` | palette, dot-matrix field, pills, cards, handles, cursors (arrow + glove), avatars, photo discs, tokens, sparkles, placeholder rows |
| `shots_a.blood` | S01–S07 (title, card waterfall, selection type, split screen, Connections, hub, dot bullet) |
| `shots_b.blood` | S08–S15 (train stand-in, break-it-down, sticker, mockup montage, giant Work, search pill, dragged box, Manage everyday) |
| `shots_c.blood` | S16–S23 (reading stand-in, schedule picker, slider, trip stand-in, orbit hub, safeguard, glyph halo, logo card) |
| `audio.blood` | 123 BPM soundtrack plan: 70-beat kick/snare/hat grid + accent list |
| `muse_tests.blood` | timeline length/starts, soundtrack WAV, deterministic + non-blank frames |

## Shot sheet

Times are timeline seconds. "Cut" = hard cut unless a transition is named.

| Shot | Span | What is on screen | How it is built (toolkit pieces) |
|---|---|---|---|
| S01 | 0.00–1.33 | "Introducing Meta ai" on the lavender field, slow scale-up | `effects.backgrounds.dot_matrix` field; word layers in a group with a `Scale` track 0.95→1.32; `enter_fade`/`enter_slide_y` for the appended words; `PostFx.Vignette` + `Grain` |
| S02 | 1.33–2.90 | Card waterfall + split title "Introducing / Meta ai" with blue gradient wipe | 14 `mini_card` groups (M squiggle via `effects.icons.squiggle`, mascot, avatars, chat, calendar) on `X`/`Y`/`Rotate`/`Scale` tracks (`OUT_CUBIC`/`OUT_BACK`); title pairs: ink copy + gradient copy fading in for the wipe |
| S03 | 2.90–5.13 | "Do more then just answer" in a resizing 8-handle selection frame, cursor + box | three text stages with tracked opacity; `frame_with_handles` group scaled per stage; `arrow_cursor` path with `X`/`Y` tracks; cursor box group with spring `Scale` |
| S04 | 5.13–7.04 | Split screen "Meet Muse / by Meta", mascot + instruction wires + dark cards | two panel rects, dot-matrix layers on the left panel only, `mascot_avatar`, three `TrimEnd` wire paths, `effects.icons.icons` (mail/bag), dark cards sliding in from the right |
| S05 | 7.04–8.57 | "Your personal AI agent" + Connections card | same split panels; white card sliding in (`enter_slide_x`), `effects.icons.marks.mark_palette_for` row (gmail, docs, keep, slides, hash, ai) with staggered `enter_pop`, blue gradient wash |
| S06 | 8.20–9.47 | Muse social hub: mascot, chat pills, orbiting app tokens | `effects.typeanim.gradient_text` wordmark, `mascot_avatar`, three `pill` groups, `token` marks with `loop_float`; radial glow made of stacked discs |
| S07 | 9.40–10.68 | White field, black dot → bullet, "Get things done." types on | dot circle with `Scale`/`X`/`Y` tracks; text with `api.anim_typewriter` |
| S08 | 10.68–12.17 | **STAND-IN**: train interior plate + wireframe grid + "Describe your goal" / "Reply mail" chips | layered gradient + window + skyline + silhouette + `blur_fx` shapes; generated grid path; chip groups with corner handles, `enter_pop` |
| S09 | 12.17–13.30 | "Muse can break it down" colour fill, cursor, click selects "down" | blue + black word layers in a scaled group; white chip behind the word; `arrow_cursor` glide |
| S10 | 13.30–14.13 | "into actionable [sticker] steps" | two text layers sliding in; `sticker()` group (white halo, gradient disc, `effects.icons.mascot`, star crown, beads) with `spring_track` scale and rocking `Rotate` |
| S11 | 14.13–15.70 | Illustrated UI mockup montage | back layer of `browser_card` groups with slower parallax scale; front stage with blue-header agent card, `pill` labels, placeholder columns, yellow highlight card, M tile, `done` pill, Facebook tile, blue tile sliding in |
| S12 | 15.70–17.60 | Giant "Work" typewriter → shrink → "Work across all" | 400 px text with `anim_typewriter`, gradient caret with stepped `X` keys; second 34 px text with faster typewriter + small caret |
| S13 | 17.60–18.67 | Search pill "Work across all apps" + icon burst | white `card` + typed text + blue send circle with `arrow-up` icon; 10 `token` marks flying from the send button with `X`/`Y`/`Scale`/`Rotate` tracks |
| S14 | 18.67–20.00 | "Browse the web" dragged selection box | `selection_box` (fill, outline, 8 handles) scaled 0.72→1.0; blue/black text crossfade; knob + leader + cursor on matching `X`/`Y` tracks |
| S15 | 20.00–22.00 | **STAND-IN**: studio desk plate + giant "Manage everyday" → small top-left line with inline app icon | plate of gradient, desk, monitor, keyboard, silhouette; two 170 px text layers with slide-in and shrink tracks; small line + `mail` mark + typed "task for you" |
| S16 | 22.00–22.68 | **STAND-IN**: study desk plate + "From organizing" pill | gradient, framed art, window, desk, teal book, silhouette; `pill` with spring pop |
| S17 | 22.68–24.03 | Schedule 2×2 time-card picker + glove cursor + click select | four `time_card` groups (white card, selection overlay fading in on 10:30 AM, label) with staggered `enter_pop`; `glove_cursor` mitten group on `X`/`Y`/`Rotate` tracks |
| S18 | 24.03–25.60 | "Shopping cart limet set" budget slider dragged $207→$250 | track + blue fill + moving cover; knob and value bubble follow one `X` track; 8 stepped value layers; category pills + hover highlight; glove cursor |
| S19 | 25.27–27.00 | **STAND-IN**: sunlit reading plate + "Trip plan" tag + blue type-on | layered plate + sparkle stars with opacity pulses; outlined tag group; typed blue text |
| S20 | 27.00–30.53 | Orbit hub, 14 tokens orbiting two centre-photo states | two `photo_disc` sets crossfading at 29.45; 14 `token` groups with densely keyed `X`/`Y` orbit tracks (converge, orbit, swirl-in, re-expand); pill pop |
| S21 | 30.53–32.10 | "built in safeguard" over a defocused page | blurred page-card group (`blur_fx`), word pairs (grey layer → black layer) appearing on the reference word timings |
| S22 | 32.10–33.18 | "[[ You stay in control ]]" + punctuation glyph halo | 38 glyph text layers on an ellipse in a slowly rotating group, staggered spring pops and tumbles; centred label |
| S23 | 33.10–34.40 | Blue squiggle logo end card, spring pop, fade to black | `effects.icons.squiggle.logo_m_gradient` with `glow`, spring `Scale` + opacity; pulsing ring; black overlay with `IN_OUT_SINE` opacity 33.58→33.95 |

### Transitions (timeline links)

| Between | Transition | Reference window |
|---|---|---|
| S05 → S06 | `zoom-blur-out` 0.37 s | 8.20–8.57 |
| S06 → S07 | `collapse-to-dot` 0.07 s | 9.40–9.47 |
| S18 → S19 | `blur-white-dissolve` 0.33 s | 25.27–25.60 |
| S22 → S23 | `white-bloom` 0.08 s | 33.10–33.18 |
| S23 | fade to black inside the shot | 33.58–33.95 |
| all other cuts | `hard-cut` (0 s overlap) | 2.90, 5.13, 7.04, 10.68, 12.17, 15.70, 18.67, 20.00, 22.00, 22.68, 24.03, 27.00, 30.53, 32.10, 33.18 |

All four bespoke transitions come from `effects/transitions` (`effects.transitions.registry.by_name`,
same timings as `effects.transitions.timings.reference_windows()`). Shot durations are set so
that overlaps land exactly on the reference windows: total = 35.25 s of shots − 0.85 s overlap
= **34.40 s**.

## Live-action stand-ins

Live footage cannot be sourced, so the four cutaways (S08 train, S15 studio desk, S16 study
desk, S19 reading) are **tasteful vector stand-ins** built from layered gradients, blurred
window light, silhouettes and props, finished with `Vignette` + `Grain`. The captions, chips,
tags and type-on overlays are the real reference copy and timings. They are clearly labelled
as stand-ins here and in the shot sheet.

## Sound

`audio.blood` builds one `blood_motion.audio.AudioPlan` for the whole timeline: two studio beds,
a 123 BPM grid (first beat 0.093 s) of 70 deep impacts (kicks), harmonic ticks on 2 & 4
(claps) and 8th/16th high ticks (hats), plus ~40 accents from the BLMO-2 `audio_events` list
(risers for whooshes, low impacts for booms, tonal ticks for pops). Rendered by the CLI to a
48 kHz stereo WAV and muxed as AAC.

## Known limits / toolkit gaps found while rebuilding

1. **`Layer.tracking()` clobbers the font size** (`lib/layer.blood`): inside `Layer.tracking`
   the struct pattern `Kind.Text { px, … }` is rebuilt as `Kind.Text { px, …, tracking: px }`
   where `px` binds to the function's *tracking* parameter, so any `.tracking(v)` call resets
   the text size. The giant "Work" (S12) is sized without tracking as a workaround.
2. **One track per property**: `layer.animate(prop, …)` keeps the first bound track
   (`prop_value` returns the first match), so `enter_fade()` followed by `exit_fade()` silently
   ignores the exit. Combining fades needs a hand-built opacity track (done throughout).
3. **No mid-shot audio for `AudioPlan`**: `Timeline.set_audio` only accepts Wave-1
   `AudioPlan` cues (bed / riser / impact / tick), so the richer `effects/sound` cue library and
   `drum_loop` / `chord_pad` generators cannot feed a scene's muxed soundtrack without a core
   arm (`Timeline.set_wav` or similar).
4. **No particle/2.5D/UI-kit packages in this branch**: no `effects/uikit` (cursor, toast,
   browser frame), no `effects/motion` particles or camera. Glove cursor, selection frames,
   browser cards, sparkles and orbit hubs are hand-built in `common.blood` / shot modules.
5. **No radial gradients / blur-behind**: glows are stacked translucent discs (visible banding
   at large radii), and backdrop blur must be applied to a blurred card layer.
6. **Touchy text metrics**: no text measurement helper on `Layer`/`FontBook`, so multi-word
   layouts with per-word colours (S03 "more" blue, S09 blue/black split, S21 word reveal) are
   positioned by estimated widths rather than measured advance.
7. **No italic/serif or script faces shipped**: the reference's italic-serif font-swap flicker
   (S03 "answer") and hand-lettered "Muse" wordmark are approximated with Roboto faces.

## Demo generation (contact sheet + side-by-side)

`tools/make_comparison.py` extracts frames from `demos/muse-rebuild.mp4` at the reference's
key timestamps, builds the labelled contact sheet and (when given the BLMO-2 reference stills
folder) the side-by-side comparison sheet committed in `demos/`.
