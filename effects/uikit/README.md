# effects.uikit — UI component kit for Blood Motion

A pure (`caps: []`) component library for making product-film scenes look like a real product:
**80 exported functions** across 11 families, tuned for 1080p with anti-aliased rounded corners,
soft shadows and the reference's light-lavender / white palette.

Every component is a **function taking one `Opts` struct with sensible defaults** and returning
`Vec<blood_motion.layer.Layer>` positioned around the origin. Wrap it in a group with
`effects.uikit.theme.group_at(layers, x, y)`, scale it with `theme.group_scaled(...)`, or animate
it with `effects.uikit.motion.*`.

```blood
// A Connections card that pops in at (900, 240):
let layers = effects.uikit.avatars.connections_card(effects.uikit.avatars.ConnectionsOpts {})
sc.add(effects.uikit.motion.pop_box(layers, 900.0, 240.0, 0.2, 0.7, blood_motion.ease.BOUNCY))

// A schedule picker sliding in:
let sched = effects.uikit.inputs.schedule_slots(effects.uikit.inputs.ScheduleSlotsOpts { selected: 1u64 })
sc.add(effects.uikit.motion.slide_box(sched, 320.0, 250.0, 0.1, -60.0, 0.0, 0.6, blood_motion.ease.OUT_EXPO))
```

Text uses the `FontBook` names from the examples (`"regular"`, `"bold"`, `"black"`); every text
component accepts `font` / `body_font` overrides.

## Design tokens (`theme`)

| Name | What it is |
|---|---|
| `BG_TOP` / `BG_BOTTOM` | Lavender field gradient endpoints (`#edecf3` → `#d8ddef`) |
| `SURFACE` / `SURFACE_SOFT` / `LAVENDER` | White card, soft panel and lavender highlight fills |
| `INK` / `INK_SOFT` / `MUTED` / `LINE` | Primary text, secondary text, muted text and hairline border |
| `ACCENT` / `ACCENT_DEEP` / `VIOLET` / `PINK` | Blue accent family and gradient partners |
| `MINT` / `GREEN` / `AMBER` / `ROSE` / `DARK` / `DARK_SOFT` | Status and dark-UI colours |
| `SELECTED` / `SELECT_BLUE` | Selected card fill (`#d6ddf1`) and blue selection box (`#d0e0fc`) |
| `grad(from, to, angle)` / `grad3(a, b, c, angle)` | Linear-gradient paints |
| `txt` / `txt_left` / `txt_right` | Centred / top-left-anchored / right-aligned text layers |
| `rrect(w, h, rx, fill)` | Filled rounded rectangle |
| `shadow_soft` / `shadow_card` / `shadow_tight` | Shadow `Fx` presets |
| `group_at` / `group_scaled` / `scaled_box` / `place` / `merge` | Layout helpers for returned layer lists |
| `text_w` / `line_count` / `longest_line_len` | Font-free text measurement helpers |
| `backdrop(w, h)` | The lavender gradient field + faint dot-matrix overlay |

## Component catalog

### Cursors & text editing (`effects.uikit.cursor`)

| Name | Description |
|---|---|
| `cursor_arrow(CursorOpts)` | Pointer arrow; `style`: `"os"` (ink + white outline), `"solid"`, `"outline"`, `"glove"` |
| `cursor_dot(DotCursorOpts)` | Round collaboration cursor dot with white ring and shadow |
| `click_ripple(RippleOpts)` | Static click ripple ring |
| `click_ripple_anim(RippleOpts, delay, dur)` | Click ripple that expands 0.3→1.5× while fading out |
| `text_caret(CaretOpts)` | Vertical text caret bar |
| `caret_anim(CaretOpts, delay, period)` | Caret that blinks on a period cycle |
| `selection_ring(SelectionOpts)` | Light-blue selection box with 8 white handle squares and optional leader line |

### Buttons (`effects.uikit.buttons`)

| Name | Description |
|---|---|
| `pill_button(PillOpts)` | Rounded pill button with centred label and optional leading/trailing icon |
| `cta_button(CtaOpts)` | Gradient CTA pill with bold label and a white arrow disc |
| `icon_button(IconButtonOpts)` | Rounded-square or circular icon button with a glyph |
| `segmented_control(SegmentedOpts)` | Soft track with a raised white pill on the active segment |

### Cards (`effects.uikit.cards`)

| Name | Description |
|---|---|
| `card(CardOpts)` | Plain rounded white card with title/subtitle/body and soft shadow |
| `glass_card(CardOpts)` | Frosted translucent card with bright rim and deep shadow |
| `gradient_border_card(CardOpts)` | Accent→violet→pink gradient border around a white panel |
| `tilted_card(TiltOpts)` | 3D-feeling rotated floating card with long soft shadow |
| `pricing_card(PricingOpts)` | Plan, price, check-list features and CTA; `highlight` = gradient variant |
| `metric_card(MetricOpts)` | Stat card: label, big value, delta pill and bar sparkline |
| `feature_card(FeatureOpts)` | Tinted icon tile + title + supporting copy |
| `profile_card(ProfileOpts)` | Banner, gradient avatar, name, role, two stats and CTA |

### Feedback & status (`effects.uikit.feedback`)

| Name | Description |
|---|---|
| `toast(ToastOpts)` | Toast notification card with tinted status disc and optional action |
| `banner(BannerOpts)` | Gradient banner with title, message and white CTA pill |
| `tooltip(TooltipOpts)` | Dark tooltip bubble with a pointer |
| `badge(BadgeOpts)` | Small pill badge with optional dot |
| `chip(ChipOpts)` | Single rounded chip/tag, active variant highlights |
| `chip_row(ChipsOpts)` | Centred row of chips with an active index |

### Identity (`effects.uikit.avatars`)

| Name | Description |
|---|---|
| `avatar(AvatarOpts)` | Circular gradient/solid avatar with initials and optional ring |
| `avatar_stack(AvatarStackOpts)` | Overlapping avatars with white rings and a "+N" chip |
| `app_icon(AppIconOpts)` | Rounded-square gradient app icon with a letter or glyph |
| `app_icon_row(AppIconRowOpts)` | Horizontal row of app icons |
| `connections_card(ConnectionsOpts)` | Reference "Connections" card: title, tray of app icons and gradient footer |

### Frames & chrome (`effects.uikit.frames`)

| Name | Description |
|---|---|
| `browser_window(BrowserOpts)` | Browser frame with traffic lights, address pill and inbox mock |
| `phone_frame(PhoneOpts)` | Phone bezel, inset screen, dynamic island and mini schedule screen |
| `laptop_frame(LaptopOpts)` | Laptop lid with inset screen, title card, wide base and notch |
| `video_player(VideoOpts)` | Dark video chrome with play button, progress track, knob and timecode |

### Chat (`effects.uikit.chat`)

| Name | Description |
|---|---|
| `chat_bubble(ChatOpts)` | Text-sized bubble; `user: true` accent fill, assistant white |
| `typing_indicator(TypingOpts)` | Static typing pill with three dots |
| `typing_anim(TypingOpts, delay, cycle, cycles)` | Typing pill whose dots pulse and fade with phase offsets |
| `comment_card(CommentOpts)` | Comment card with avatar, timestamp, copy and like row |
| `quote_card(QuoteOpts)` | Quote/transcript card with accent bar, quote mark and attribution |

### Inputs & layout (`effects.uikit.inputs`)

| Name | Description |
|---|---|
| `search_bar(SearchBarOpts)` | White search pill with leading glyph and blue send button |
| `command_palette(CommandPaletteOpts)` | Spotlight panel: search row, divider and command rows with hints |
| `keycap(KeycapOpts)` | Keyboard keycap with raised bottom edge |
| `shortcut_hint(ShortcutOpts)` | Row of keycaps plus a muted hint label |
| `toggle(ToggleOpts)` | Pill switch with raised knob (on/off) |
| `checkbox(CheckOpts)` | Checkbox with optional label |
| `radio(RadioOpts)` | Radio button with optional label |
| `slider(SliderOpts)` | Budget slider with fill, ringed knob, value bubble and min/max labels |
| `progress_bar(ProgressOpts)` | Rounded progress bar with trimmed round-capped fill |
| `progress_anim(ProgressOpts, delay, dur)` | Progress bar whose fill reveals from 0 to value |
| `stepper(StepperOpts)` | Numbered wizard steps joined by connectors |
| `tabs(TabsOpts)` | Underline tab bar with accent indicator on the active tab |
| `list_rows(ListRowsOpts)` | List/table card with avatar dots, title, subtitle, value and dividers |
| `schedule_slots(ScheduleSlotsOpts)` | Headline + four time cards (10:30 AM / 12:00 PM / 3:30 PM / 5:00 PM) |
| `calendar_grid(CalendarOpts)` | Month grid with weekday header and highlighted selected day |

### Dashboard & product (`effects.uikit.dashboard`)

| Name | Description |
|---|---|
| `search_result(SearchResultOpts)` | Search result card: favicon tile, title, url, snippet, badge |
| `map_pin(MapPinOpts)` | Teardrop map pin with hole, ground shadow and label pill |
| `rating_stars(RatingOpts)` | Star rating row with filled count and review count |
| `notification_bell(BellOpts)` | Bell button with rose count badge |
| `bell_anim(BellOpts, delay, cycle, cycles)` | Bell that rocks in a periodic wobble |
| `sidebar_shell(SidebarShellOpts)` | App shell: sidebar nav, header, button, metric tiles and bar chart |
| `chart_panel(ChartPanelOpts)` | Chart panel with metric, delta pill, gridlines and rounded bars |
| `chart_anim(ChartPanelOpts, delay, dur)` | Chart whose bars spring up one after another |
| `orbit_ring(OrbitOpts)` | Hub with centre app tile, orbit rings and orbiting app icons |
| `orbit_spin(OrbitOpts, turns, period)` | Orbit hub with its icon ring spinning continuously |

### Icons (`effects.uikit.icons`)

| Name | Description |
|---|---|
| `icon(name, size, color, width)` | Named inline glyph: `check`, `plus`, `close`, `chevron-*`, `arrow-*`, `search`, `play`, `pause`, `menu`, `bell`, `heart`, `star`, `calendar`, `mail`, `user`, `home`, `grid`, `more`, `sliders`, `sparkle`, `clock`, `image`, `folder`, `volume`, `fullscreen`, `dot` |
| `icon_group(name, size, color, width)` | The same glyph wrapped in a group |

### Motion helpers (`effects.uikit.motion`)

| Name | Description |
|---|---|
| `pop_layer(l, delay, from_scale, spring)` | Spring scale-in + fade on one layer |
| `slide_layer(l, delay, dx, dy, dur, ease)` | Slide + fade on one layer |
| `fade_layer(l, delay, dur)` | Fade one layer in |
| `pulse_layer(l, amount, period)` | Breathing scale loop |
| `float_layer(l, amp, period)` | Vertical float loop |
| `blink_layer(l, low, period)` | Opacity blink loop |
| `spin_layer(l, turns, period)` | Continuous rotation loop |
| `pop_box(layers, x, y, delay, from_scale, spring)` | Group at `(x, y)` and pop the whole component in |
| `slide_box(layers, x, y, delay, dx, dy, dur, ease)` | Group at `(x, y)` and slide the whole component in |
| `pulse_box(layers, x, y, amount, period)` | Group at `(x, y)` that breathes forever |
| `cascade_fade(layers, delay, step, dur)` | Fade a list of layers in one after another |
| `cascade_pop(layers, delay, step, from_scale, spring)` | Pop a list of layers in one after another |
| `cascade_slide(layers, delay, step, dx, dy, dur, ease)` | Slide a list of layers in one after another |
| `wave_opacity(l, delay, low, cycle, cycles)` | Looping opacity wave over `cycles` cycles |
| `box(layers)` | Wrap layers in a group |

### Registry (`effects.uikit.registry`)

`names()` returns every exported name above, `count()` its length, `has(name)` does a
case/separator-insensitive lookup, and `families()` lists the 11 families.

## Demo & contact sheets

`examples/uikit-gallery` renders four 1920×1080 labelled contact sheets and a 5-second
1280×720@30 animated MP4. From the repo root:

```sh
export PATH="$HOME/.blood/bin:$PATH"
blood run examples.uikit_gallery.main -- controls still --at 0.05 --out effects/uikit/renders/uikit-controls.png
blood run examples.uikit_gallery.main -- cards    still --at 0.05 --out effects/uikit/renders/uikit-cards.png
blood run examples.uikit_gallery.main -- media    still --at 0.05 --out effects/uikit/renders/uikit-media.png
blood run examples.uikit_gallery.main -- flow     still --at 0.05 --out effects/uikit/renders/uikit-flow.png
blood run examples.uikit_gallery.main -- anim     render --out effects/uikit/renders/uikit-demo.mp4
```

Rendered artefacts are committed under `effects/uikit/renders/`:

- `uikit-controls.png` — cursors, buttons, toggle/checkbox/radio, slider, progress, stepper, tabs, keycaps, search bar, command palette
- `uikit-cards.png` — card variants, pricing, metric, feature, profile, toast, banner, tooltip/badge, chips, comment, quote
- `uikit-media.png` — avatars, app icons, Connections card, browser/phone/laptop/video frames, chat bubbles, search result, map pin, stars, bell, orbit ring, chart panel
- `uikit-flow.png` — sidebar app shell, schedule slots, calendar grid, list rows
- `uikit-demo.mp4` — staggered pop/slide entrances, click ripples, moving cursor, revealing progress bar, pulsing typing dots, growing chart bars and ringing bell

## Tests

Each family has a sibling `*_tests.blood` with behavioural assertions (layer counts, geometry,
animation track samples). `registry_tests.blood` includes a render-check on a 160×90 scene that
asserts pixels and determinism. Run with `blood test effects/uikit/`.
