# effects/icons — icon & logo asset kit

Pure-vector icon, app-mark, squiggle-logo, mascot and orbit helpers for Blood Motion. Every
mark is built from `blood_motion.layer` path shapes (no external files, `caps: []`), parameterised
by size, colour and stroke weight, and deterministic (no wall-clock, no unseeded randomness).

```sh
blood check && blood test

# contact sheet PNG (1600×1720, every icon + mark + logo + mascot)
blood run examples.icons_kit.sheet.main -- still --at 0 --out renders/icons-contact-sheet.png

# demo MP4 (5 s, 1280×720@60): app-icon orbit + bobbing/blinking mascot + logo end card
blood run examples.icons_kit.motion.main -- render --out renders/icons-orbit-mascot.mp4
blood run examples.icons_kit.motion.main -- still --at 3.8 --out renders/icons-orbit-still.png
```

## API at a glance

| Module | Functions | Notes |
|---|---|---|
| `effects.icons.icons` | `icon(name, size, color, weight)`, `icon_auto(name, size, color)`, `names()`, `has(name)` | 81 rounded-stroke UI icons as single path layers |
| `effects.icons.marks` | `mark(name, size, tile, glyph)`, `mark_palette_for(name, size)`, `mark_palette(name)`, `names()`, `has(name)` | 32 app-icon tiles (rounded square + glyph), curated palette |
| `effects.icons.squiggle` | `logo_m(size, color, weight)`, `logo_m_gradient(size, from, to, weight)`, `squiggle(variant, size, color, weight)`, `logo_badge(size, bg, fg)`, `variants()`, `weight_for(size)` | Muse-style double-hump M squiggle + wave/triple/loop/zigzag |
| `effects.icons.mascot` | `mascot(size, body, accent)`, `mascot_animated(size, body, accent, amp, period)` | Blob body + cheeks + dot eyes + smile; animated adds idle bob + blinks |
| `effects.icons.orbit` | `orbit(names, OrbitSpec)`, `orbit_marks(names, OrbitSpec)`, `positions(count, radius, start_angle)`, `ring(OrbitSpec, color, weight)`, `spec()` | N items on a circle, angular spacing, spring pop-in stagger |
| `effects.icons.svgpath` | `parse_svg_path(d, view_box, size)`, `svg_stroke(d, view_box, size, color, weight)`, `svg_fill(d, view_box, size, color)`, `command_count(d)` | Imports arbitrary SVG `d` strings (relative, S/T, arcs → cubics) |
| `effects.icons.registry` | `icons()`, `marks()`, `squiggles()`, `names()`, `has(name)`, `build(name, size, color, weight)` | One name list / lookup across the whole kit |

### Usage

```blood
let heart = effects.icons.icons.icon_auto("heart", 48.0, blood_motion.color.hex("#ff3b6b")) ?? blood_motion.layer.circle(1.0)
heart.move_to(640.0, 360.0)
sc.add(heart)

let slackish = effects.icons.marks.mark_palette_for("hash", 64.0) ?? blood_motion.layer.circle(1.0)
slackish.move_to(120.0, 120.0)
sc.add(slackish)

let m = effects.icons.squiggle.logo_m_gradient(120.0, blood_motion.color.hex("#0064fa"), blood_motion.color.hex("#1876fd"), 15.0)
let mascot = effects.icons.mascot.mascot_animated(220.0, blood_motion.color.hex("#e8d8c3"), blood_motion.color.hex("#ff9aa2"), 10.0, 1.8)
mascot.move_to(640.0, 360.0)   // move the returned wrapper; the bob stays centred on its origin

let cfg = effects.icons.orbit.spec()
cfg.cx = 640.0; cfg.cy = 360.0; cfg.radius = 230.0; cfg.size = 52.0; cfg.stagger = 0.06
for l in effects.icons.orbit.orbit_marks(["hash", "notion", "gmail", "meta"], cfg).view_of() {
    sc.add(l.clone())
}

let imported = effects.icons.svgpath.svg_stroke("M 4 12 A 8 8 0 1 1 20 12 A 8 8 0 1 1 4 12 Z", 24.0, 48.0, blood_motion.color.WHITE, 3.0)
```

## UI icons (81)

| Name | Description |
|---|---|
| `check` | Tick mark (aliases `tick`) |
| `cross` | X / close (aliases `x`, `close`) |
| `plus` | Add / plus (alias `add`) |
| `minus` | Remove / minus (alias `remove`) |
| `arrow-right` | Arrow pointing right |
| `arrow-down-right` | Arrow pointing down-right |
| `arrow-down` | Arrow pointing down |
| `arrow-down-left` | Arrow pointing down-left |
| `arrow-left` | Arrow pointing left |
| `arrow-up-left` | Arrow pointing up-left |
| `arrow-up` | Arrow pointing up |
| `arrow-up-right` | Arrow pointing up-right |
| `chevron-right` | Right-pointing chevron |
| `chevron-down` | Down-pointing chevron |
| `chevron-left` | Left-pointing chevron |
| `chevron-up` | Up-pointing chevron |
| `search` | Magnifier (alias `magnifier`) |
| `cart` | Shopping cart with wheels |
| `bag` | Shopping bag with handle |
| `chat` | Speech bubble with tail (alias `message`) |
| `video` | Video camera body + lens (alias `camcorder`) |
| `doc` | Document with folded corner and lines (aliases `document`, `file`) |
| `calendar` | Calendar with binder rings and date dots |
| `mail` | Envelope (aliases `email`, `envelope`) |
| `cloud` | Cloud outline |
| `lock` | Padlock with keyhole |
| `shield` | Shield outline |
| `bolt` | Lightning bolt (aliases `flash`, `zap`) |
| `star` | Five-point star outline |
| `heart` | Heart outline |
| `gear` | Cog with eight teeth (alias `settings`) |
| `bell` | Notification bell with clapper |
| `user` | Person silhouette (aliases `person`, `account`) |
| `home` | House with door |
| `folder` | File folder |
| `clock` | Clock face with hands (alias `time`) |
| `map-pin` | Location pin with inner dot (aliases `location`, `pin`) |
| `filter` | Funnel filter |
| `image` | Picture frame with sun and hills (aliases `photo`, `picture`) |
| `code` | Angle brackets + slash |
| `terminal` | Console window with prompt (alias `console`) |
| `sparkle` | Four-point sparkle (aliases `spark`, `ai`) |
| `brain` | Two-lobed brain outline |
| `globe` | Globe with meridians (aliases `world`, `web`) |
| `cash` | Banknote with centre coin (aliases `money`, `bill`) |
| `card` | Credit card with stripe (alias `creditcard`) |
| `truck` | Delivery truck (aliases `delivery`, `shipping`) |
| `wifi` | Wi-Fi arcs + dot (alias `signal`) |
| `battery` | Battery casing with charge bar |
| `play` | Play triangle |
| `pause` | Two pause bars |
| `download` | Down arrow into tray |
| `upload` | Up arrow out of tray |
| `share` | Three connected nodes |
| `link` | Two chain capsules (alias `chain`) |
| `edit` | Pencil (alias `pencil`) |
| `trash` | Trash bin with lid and slats (aliases `delete`, `bin`) |
| `eye` | Eye with pupil (alias `view`) |
| `list` | Bulleted list (alias `menu`) |
| `grid` | Four rounded tiles (alias `apps`) |
| `chart` | Axes with rising line (aliases `graph`, `analytics`) |
| `percent` | Percent sign with two dotted circles (alias `discount`) |
| `tag` | Price tag with hole (alias `price`) |
| `gift` | Gift box with bow |
| `music` | Musical note (alias `note`) |
| `mic` | Microphone with stand (alias `microphone`) |
| `headphones` | Over-ear headphones (alias `audio`) |
| `camera` | Camera body with lens |
| `bookmark` | Bookmark ribbon |
| `print` | Printer with paper (alias `printer`) |
| `save` | Floppy disk |
| `send` | Paper plane (alias `paperplane`) |
| `refresh` | Circular arrow (aliases `reload`, `sync`) |
| `info` | Circled i (alias `information`) |
| `warning` | Warning triangle with exclamation (alias `alert`) |
| `lightbulb` | Lightbulb (alias `idea`) |
| `rocket` | Rocket with fins and flame |
| `stop` | Rounded stop square |
| `skip` | Skip-forward triangle + bar (alias `next`) |
| `external` | Open-in-new arrow out of box (alias `open`) |
| `eye-off` | Eye with slash (alias `hidden`) |

> `pushpin` (alias `pin2`) is also available as a hidden alias in the `draw` table for a pushpin glyph.

## App-icon marks (32)

Each mark is a rounded-square tile (`size * 0.24` radius) with a white/brand glyph; use
`mark_palette_for(name, size)` for the curated colours or `mark(name, size, tile, glyph)` to
override both.

| Name | Description |
|---|---|
| `hash` | Slack-ish hash/octothorpe on plum tile |
| `notion` | Notion-ish N in a square on white tile |
| `gmail` | Gmail-ish M envelope on white tile (red glyph) |
| `asana` | Asana-ish three dots on white tile |
| `shopify` | Shopify-ish S curve on green tile |
| `google` | Google-ish G ring on white tile (blue glyph) |
| `meta` | Meta-ish infinity loop on blue tile |
| `figma` | Figma-ish four rounded shapes on white tile |
| `github` | GitHub-ish cat head with ears on charcoal tile |
| `dropbox` | Dropbox-ish open diamond on white tile |
| `spotify` | Spotify-ish circle with three waves on green tile |
| `zoom` | Zoom-ish camcorder glyph on blue tile |
| `calendar` | Calendar sheet with binder rings on white tile |
| `mail` | Envelope on blue tile |
| `chat` | Speech bubble with line on emerald tile |
| `docs` | Document with three text lines on blue tile |
| `sheets` | Spreadsheet grid on green tile |
| `slides` | Presentation board with stand on yellow tile |
| `maps` | Map pin on green tile |
| `notes` | Note page with lines on yellow tile |
| `drive` | Triangle drive glyph on white tile |
| `keep` | Keep-style note with lines on yellow tile |
| `ai` | Four-point sparkle on violet tile |
| `cloud` | Cloud glyph on sky tile |
| `music` | Double note on rose tile |
| `camera` | Camera glyph on dark tile |
| `pay` | Card glyph on indigo tile |
| `health` | Heart glyph on red tile |
| `design` | Pencil glyph on orange tile |
| `meet` | Video glyph on green tile |
| `shop` | Shopping bag glyph on olive tile |
| `code` | Code brackets glyph on slate tile |

## Squiggle logos

| Name | Description |
|---|---|
| `logo_m(size, color, weight)` | Double-hump M squiggle, thick round stroke |
| `logo_m_gradient(size, from, to, weight)` | Same M filled with a 35° linear gradient |
| `logo_badge(size, bg, fg)` | Circular token with the M squiggle inside |
| `squiggle("m" \| "wave" \| "triple" \| "loop" \| "zigzag", ...)` | Squiggle variants (see `variants()`) |

## Mascot

| Name | Description |
|---|---|
| `mascot(size, body, accent)` | Static blob: soft body, rosy cheeks, dot eyes, smile |
| `mascot_animated(size, body, accent, amp, period)` | Same plus idle bob (`amp` px, `period` s) and periodic blinks |

## Orbit helper

`OrbitSpec` fields: `cx`, `cy`, `radius`, `size`, `color`, `weight` (0 = auto), `start_angle`
(degrees, default −90 = top), `stagger` (s per item), `start_at`, `pop_from` (scale, 0 disables
the pop-in), `spring`. `positions()` returns flat `[x0, y0, …]` pairs; `ring()` draws an optional
guide circle. `orbit()` resolves UI icon names, `orbit_marks()` resolves app-icon marks with
the curated palette and skips unknown names.

## SVG path importer

`parse_svg_path(d, view_box, size)` normalises arbitrary SVG path data (absolute/relative
`M L H V C S Q T A Z`, implicit repeats, scientific notation) into absolute `M L Q C Z`
commands with arcs converted to cubic Béziers, scaled from a square `view_box` to `size` px and
centred on (0, 0). `svg_stroke` / `svg_fill` wrap the result in a `layer.path`.

## Tests

`effects/icons/*_tests.blood` (22 tests) cover: name coverage and uniqueness, alias
resolution, stroke weight scaling, mark palette + override, squiggle variants and gradient
paint, mascot composition / bob / blink schedule, orbit geometry + stagger tracks, SVG path
normalisation (relative, H/V, implicit repeats, S/T reflection, arc → cubic, degenerate arc),
plus render checks (160×90 frames with pixel assertions and determinism).

## Files

- `geom.blood` — 24×24 vector pen (lines, cubics, arcs, rounded rects)
- `icons.blood` — 81 UI icons + `icon` / `icon_auto` / `names`
- `marks.blood` — 32 app-icon marks + curated palette
- `squiggle.blood` — M squiggle + variants + gradient + badge
- `mascot.blood` — blob mascot + idle/blink animation
- `orbit.blood` — icon-orbit layout helper
- `svgpath.blood` — SVG path parser / importer
- `registry.blood` — aggregated name lists and lookup
- `../examples/icons-kit/` — `sheet.blood` contact sheet + `motion.blood` demo
