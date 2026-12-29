# effects.sound — procedural sound design & music pack

A pure-Blood (`caps: []`) extension for Blood Motion that gives scenes the audio vocabulary of a
polished product film: **40 named procedural cues**, **music generators** (beat grid, drum loop,
chord pad, arpeggio, structured mini-track) and a **beat-grid importer** for the reference ad's
`timeline.json`.

Everything is deterministic (seeded xorshift noise, no wall-clock), stereo 48 kHz, and built on
top of Wave-1 `audio.sfx.Track` plus the Wave-1 `AudioPlan` (via `audio.sfx` / `audio`).

## Quick start

```blood
// Build a short soundtrack from named cues + music generators.
let tr = audio.sfx.Track.new(audio.ms_to_ns(4000.0), audio.SR)
effects.sound.music.drum_loop(mut tr, 0.0, 2u64, 123.0, -6.0)
effects.sound.registry.play(mut tr, "whoosh_reverse", 0.0, -8.0)
effects.sound.registry.play(mut tr, "impact", 0.98, -6.0)
effects.sound.registry.play(mut tr, "notification_ping", 1.4, -8.0)
effects.sound.music.chord_pad(mut tr, 0.0, 4.0, 220.0, true, -12.0)
let mastered: audio.Buffer = tr.master_clean(-16.0, -1.5)
let wav: Vec<u8> = audio.encode_wav_i16(mastered) ??
```

Cues can also be called directly (explicit parameters) or by name:

```blood
effects.sound.cues.whoosh_filtered(mut tr, 1.2, 0.5, 900.0, 3200.0, 2.4, -0.5, 0.5, -6.0)
effects.sound.registry.play(mut tr, "bell", 2.0, -10.0)   // names are case/separator-insensitive
```

Name lookup helpers: `effects.sound.registry.names()` (all 40), `has(name)`,
`duration(name)`, `description(name)`, `play(tr, name, at_s, gain_db) -> bool`.

## Cue table (40 named cues)

All cue functions take a mutable `audio.sfx.Track` first and a `gain_db` dBFS level last.
`pan` is `-1..1` (equal-power). Default parameters below are what `registry.play` uses.

| # | Name | Blood function & parameters | Registry defaults | Description |
|---|---|---|---|---|
| 1 | `whoosh_short` | `cues.whoosh_short(tr, at_s, pan0, pan1, gain_db)` | `pan0 -0.6, pan1 0.6` | Short air whoosh, 480→3400 Hz, 0.30 s |
| 2 | `whoosh_long` | `cues.whoosh_long(tr, at_s, dur_s, pan0, pan1, gain_db)` | `dur 1.5, pan -0.7→0.7` | Long two-layer travel whoosh |
| 3 | `whoosh_reverse` | `cues.whoosh_reverse(tr, at_s, dur_s, pan0, pan1, gain_db)` | `dur 0.8, pan 0.7→-0.7` | Reverse pre-drop swell into a hard cut |
| 4 | `whoosh_filtered` | `cues.whoosh_filtered(tr, at_s, dur_s, f0, f1, q, pan0, pan1, gain_db)` | `dur 0.6, 700→2800 Hz, q 2.5` | Band-passed noise sweep with explicit f0/f1/q |
| 5 | `swoosh` | `cues.swoosh(tr, at_s, pan0, pan1, gain_db)` | `pan -0.5→0.5` | Fast bright swoosh + opposing shimmer layer |
| 6 | `transition_swish` | `cues.transition_swish(tr, at_s, dur_s, gain_db)` | `dur 0.55` | Wide stereo scene-transition swish |
| 7 | `pop` | `cues.pop(tr, at_s, freq_hz, pan, gain_db)` | `420 Hz, pan 0` | Soft pitch-dropping sine pop with micro click |
| 8 | `click` | `cues.click(tr, at_s, pan, gain_db)` | `pan 0` | Paired mouse-button down + up click (52 ms gap) |
| 9 | `tick` | `cues.tick(tr, at_s, freq_hz, pan, gain_db)` | `660 Hz, pan 0` | Short pitched UI tick |
| 10 | `type_key` | `cues.type_key(tr, at_s, pan, gain_db)` | `pan 0` | Mechanical keyboard key press |
| 11 | `cursor_blip` | `cues.cursor_blip(tr, at_s, pan, gain_db)` | `pan 0` | Tiny rising cursor blip (1600→2200 Hz) |
| 12 | `ui_hover` | `cues.ui_hover(tr, at_s, pan, gain_db)` | `pan 0` | Soft felt hover tick |
| 13 | `hit_soft` | `cues.hit_soft(tr, at_s, pan, gain_db)` | `pan 0` | 115→55 Hz soft felt thump |
| 14 | `hit_hard` | `cues.hit_hard(tr, at_s, pan, gain_db)` | `pan 0` | 150→42 Hz hard hit with wood + metal edge |
| 15 | `sub_boom` | `cues.sub_boom(tr, at_s, gain_db)` | — | 78→28 Hz deep sub boom, ~0.95 s |
| 16 | `impact` | `cues.impact(tr, at_s, pitch, gain_db)` | `pitch 1.0` | Cinematic impact (Wave-1 `add_cinema_impact`) |
| 17 | `riser` | `cues.riser(tr, at_s, dur_s, gain_db)` | `dur 1.5` | Anticipation riser peaking at `at_s + dur_s` |
| 18 | `riser_2s` | `cues.riser_2s(tr, at_s, gain_db)` | 2.0 s | 2 s anticipation riser peaking at `at_s + 2.0` |
| 19 | `riser_4s` | `cues.riser_4s(tr, at_s, gain_db)` | 4.0 s | 4 s anticipation riser peaking at `at_s + 4.0` |
| 20 | `downlifter` | `cues.downlifter(tr, at_s, dur_s, gain_db)` | `dur 1.0` | Descending tone + air sweep after a drop |
| 21 | `zip` | `cues.zip(tr, at_s, dur_s, f0, f1, pan0, pan1, gain_db)` | `dur 0.22, 700→4200 Hz, -0.5→0.5` | Fast tone glide + air sweep |
| 22 | `shuffle` | `cues.shuffle(tr, at_s, dur_s, gain_db)` | `dur 0.5` | 12-tick seeded stereo shuffle |
| 23 | `sparkle_chime` | `cues.sparkle_chime(tr, at_s, count, pan, gain_db)` | `count 7, pan 0` | D-major pentatonic glass chime cluster |
| 24 | `bell` | `cues.bell(tr, at_s, freq_hz, pan, gain_db)` | `880 Hz, pan 0` | Modal bell strike with octave shimmer |
| 25 | `ding` | `cues.ding(tr, at_s, freq_hz, pan, gain_db)` | `1174.66 Hz, pan 0` | Bright short glass ding |
| 26 | `notification_ping` | `cues.notification_ping(tr, at_s, pan, gain_db)` | `pan 0` | Two-note E6→B6 notification ping |
| 27 | `success_chord` | `cues.success_chord(tr, at_s, gain_db)` | — | Rising C6–E6–G6 success chimes |
| 28 | `error_buzz` | `cues.error_buzz(tr, at_s, gain_db)` | — | Gated dual odd-harmonic error buzz |
| 29 | `camera_shutter` | `cues.camera_shutter(tr, at_s, pan, gain_db)` | `pan 0` | Two-click mechanical camera shutter |
| 30 | `unlock_open` | `cues.unlock_open(tr, at_s, pan, gain_db)` | `pan 0` | Latch click + rising glide + confirm chime |
| 31 | `glitch_blip` | `cues.glitch_blip(tr, at_s, pan, gain_db)` | `pan 0` | Bit-crushed sample-and-hold glitch blip |
| 32 | `vinyl_crackle` | `cues.vinyl_crackle(tr, at_s, dur_s, gain_db)` | `dur 2.0` | Seeded vinyl crackle and hiss bed |
| 33 | `breath_room_tone` | `cues.breath_room_tone(tr, at_s, dur_s, gain_db)` | `dur 2.0` | Soft airy breath / room-tone swell |
| 34 | `tape_stop` | `cues.tape_stop(tr, at_s, dur_s, gain_db)` | `dur 0.5` | Tape-stop pitch and envelope collapse |
| 35 | `kick` | `cues.kick(tr, at_s, gain_db)` | — | Synth kick (135→44 Hz sub + wood + click) |
| 36 | `snare` | `cues.snare(tr, at_s, gain_db)` | — | Synth snare (noise + 195 Hz tone) |
| 37 | `hat` | `cues.hat(tr, at_s, open, gain_db)` | `open false` | Hi-hat tick (45 ms closed / 160 ms open) |
| 38 | `pluck` | `cues.pluck(tr, at_s, freq_hz, pan, gain_db)` | `110 Hz, pan 0` | Additive bass pluck note (0.36 s) |
| 39 | `pad` | `music.chord_pad(tr, at_s, dur_s, root_hz, minor, gain_db)` | `dur 2.0, 220 Hz, major` | Detuned additive chord pad |
| 40 | `arp` | `music.arpeggio(tr, at_s, bars, bpm, root_hz, minor, gain_db)` | `bars 1, 120 BPM, 220 Hz, major` | Bar-length 8th-note arpeggio |

## Music generators (`effects.sound.music`)

| Function | Purpose |
|---|---|
| `beat_sec(bpm)`, `bar_sec(bpm)`, `beat_time(bpm, offset_s, beat)` | Beat/bar grid maths (clamped 30–300 BPM, 4/4) |
| `drum_loop(tr, at_s, bars, bpm, gain_db)` | BPM-locked drum loop: kick on every beat, snare on 2 & 4, 8th hats + open hats + ghost 16ths, root/fifth bass plucks |
| `chord_pad(tr, at_s, dur_s, root_hz, minor, gain_db)` | Warm four-note detuned additive pad with slow attack/release |
| `arpeggio(tr, at_s, bars, bpm, root_hz, minor, gain_db)` | 8th-note arpeggio across root/third/fifth/octave using `pluck` |
| `mini_track(bpm, bars_per_section)` | Structured **intro / build / drop / outro** builder returning a Wave-1 `AudioPlan` (bed + ticks + risers + impacts) |
| `mini_track_seconds(bpm, bars_per_section)` | Length of that mini-track (4 sections) |
| `mini_track_wav(bpm, bars_per_section)` | Renders the plan to mastered 48 kHz/16-bit WAV bytes |
| `mini_track_audio(tr, at_s, bpm, bars_per_section, gain_db)` | The same structure rendered with the real generators (pad, arp, hats, drum loop) |

`mini_track` is Wave-1 compatible: pass the returned `AudioPlan` to `Scene.set_audio` /
`Timeline.set_audio` and the CLI muxes it. `mini_track_audio` produces the richer custom mix.

## Beat-grid import (`effects.sound.beatgrid`)

Reads the BLMO-2 reference `timeline.json` shape —
`{"beats": [{"t": 0.093, "bar": 1, "beat_in_bar": 1}, ...]}` — and schedules cues on it:

```blood
let json = std.sys.Fs.read_text("timeline.json")?       // host example
let grid = effects.sound.beatgrid.from_timeline_json(json) ?? effects.sound.beatgrid.from_times([])
effects.sound.beatgrid.schedule_on_beats(mut tr, grid, "tick", 0u64, 1u64, -14.0)  // every beat
effects.sound.beatgrid.schedule_snapped(mut tr, grid, 3.51, "impact", -6.0)        // snap a cue time
let t = effects.sound.beatgrid.time_at_bar(grid, 3u64, 1u64)                       // bar/beat lookup
```

Helpers: `beat_times_from_json(json)`, `from_times(times)`, `from_timeline_json(json)`,
`snap(grid, t_s)`, `beats_between(grid, t0, t1)`, `time_at_bar(grid, bar, beat_in_bar)`,
`schedule_on_beats(tr, grid, name, from_index, stride, gain_db)`,
`schedule_on_times(tr, times, name, gain_db)`, `schedule_snapped(...)`.

## Demo reel & contact sheet

`examples/sound-reel` renders every registry cue in order, masters the reel to −16 LUFS, and draws
a contact sheet with each cue's real RMS envelope:

```sh
blood run examples.sound_reel.main -- wav                      # demos/sound-reel.wav
blood run examples.sound_reel.main -- mini                     # demos/mini-track.wav
blood run examples.sound_reel.main -- still --out demos/sound-reel-sheet.png
ffmpeg -y -loop 1 -i demos/sound-reel-sheet.png -i demos/sound-reel.wav \
  -c:v libx264 -tune stillimage -pix_fmt yuv420p -r 30 -c:a aac -b:a 160k \
  -shortest demos/sound-reel.mp4
```

Committed demos: `demos/sound-reel.mp4` (36 s reel with the labelled contact sheet),
`demos/sound-reel-sheet.png` (1600×1000 contact sheet).

## Tests

`blood check` and `blood test effects/sound` (14 tests):

- every registry cue is audible, deterministic (byte-identical repeat render), and silent after
  its declared tail;
- reverse whoosh builds into its cut and tape stop collapses;
- 2 s riser peaks at the hit and is silent after; panning puts energy on the right side;
  shuffle is seeded and repeatable;
- beat maths (123 BPM ≈ 0.4878 s), drum loop/pad/arp audible + deterministic, `mini_track`
  `AudioPlan` renders non-silent through `blood_motion.audio.plan_wav`, and `mini_track_audio`
  sounds in all four sections;
- `timeline.json` beat parsing, BPM estimation, snapping, bad/empty JSON handling, and
  strided beat scheduling.

## Files

```
effects/sound/
  package.blood     effects.sound (deps: blood_motion, audio, audio.sfx; caps: [])
  synth.blood       deterministic helpers: dB/pan, seeded noise, noise_sweep, noise_burst, swept_tone
  cues.blood        40 cue functions
  registry.blood    names(), duration(), description(), has(), play()
  music.blood       beat grid, drum_loop, chord_pad, arpeggio, mini_track*
  beatgrid.blood    timeline.json beats[] import + beat scheduling
  *_tests.blood     behavioural tests
examples/sound-reel/ demo reel + contact-sheet composition
```
