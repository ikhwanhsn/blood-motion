# effects.templates — 12 ready-made motion-graphics ad templates

A pure (`caps: []`), deterministic library of **12 complete ad compositions** built entirely from
the Wave-1 engine and the Wave-2 packages (`uikit`, `typeanim`, `backgrounds`, `icons`,
`transitions`, `pixel`, `sound`). Every template is a function taking one typed props struct and
returning a `blood_motion.scene.Scene` (or, for `logo-reveal`, a two-shot `Timeline`). Each scene
ships its animation, background, post effects and a beat-aligned audio plan, so it renders to an
MP4 with sound through the normal CLI.

```blood
// Build and render a template from any example package that depends on effects.templates:
let p = effects.templates.common.Props {
    title: "Meet Aurora".clone(),
    subtitle: "The calmer way to run your week".clone(),
    bullets: ["Instant sync", "Smart inbox", "Team views"],
    brand: blood_motion.color.hex("#2f6bfa"),
    accent: blood_motion.color.hex("#8b5cf6"),
    palette: "lavender".clone(),
    duration: 3.2,
    cta: "Start free".clone(),
    logo: "Aurora".clone(),
    tagline: "Make it move".clone(),
}
let sc = effects.templates.launch.launch(p)                 // Scene, 1280x720@30, with audio
let tl = effects.templates.logo_reveal.logo_reveal(p)       // Timeline with white-bloom transition

// or resolve by name (loose case/separator-insensitive lookup):
let sc2 = effects.templates.registry.build("pricing", p) ?? sc
let tl2 = effects.templates.registry.timeline("logo-reveal", p)
```

## Props (`effects.templates.common.Props`)

Every template takes the same typed struct (fields it does not read are ignored):

| Field | Type | Default | Meaning |
|---|---|---|---|
| `title` | `str` | `"Aurora"` | Headline / product / event name / author |
| `subtitle` | `str` | `"The calm workspace for fast teams"` | Supporting line / quote / venue |
| `bullets` | `Vec<str>` | 3 items | Feature cards, plan names, chips, steps, captions |
| `brand` | `Rgba` | `#2f6bfa` | Primary brand colour (accents, pills, gradients) |
| `accent` | `Rgba` | `#8b5cf6` | Secondary gradient partner / highlight colour |
| `palette` | `str` | `"lavender"` | Background palette: `lavender`, `midnight`, `sunset`, `pastel`, `mono`, `neon` |
| `duration` | `f32` | `3.2` | Composition length in seconds (audio is generated to match) |
| `fps` | `u64` | `30` | Frame rate |
| `cta` | `str` | `"Start free"` | CTA button label |
| `logo` | `str` | `"Muse"` | Brand word / handle / URL root |
| `tagline` | `str` | `"Make it move"` | Logo-reveal tagline |

Helpers: `common.Props.new()`, `common.with_props_duration(p, d)`, `common.bullet(p, i, fallback)`.

## Template catalog

| # | Module / registry name | Function | Returns | Props used | Background · motion · FX highlights |
|---|---|---|---|---|---|
| 1 | `launch` · `product-launch` | `launch(p)` | Scene | title, subtitle, brand, accent, palette, duration, cta | `dotMatrix` field · gradient kinetic headline with `anim_back_out`, three `feature_card`s popped in, `cta_button` · Vignette + Grain |
| 2 | `app_promo` · `app-promo` | `app_promo(p)` | Scene | title, subtitle, bullets, brand, accent, palette, duration, logo, cta | `meshGradient` · `phone_frame` sliding in, icon call-out rows, `app_icon_row`, badge · Vignette + Grain |
| 3 | `feature_highlight` · `feature-highlight` | `feature_highlight(p)` | Scene | title, subtitle, bullets, brand, accent, palette, duration, cta | `blueprintGrid` · `anim_elastic` headline, three staggered `feature_card`s, `reveals.underline` draw-on · Vignette + Grain |
| 4 | `testimonial` · `testimonial` | `testimonial(p)` | Scene | title (author), subtitle (quote), bullets (role, proof), brand, accent, palette, duration, logo | `aurora` · quote card with `anim_word_pop` typography, `avatar`, `rating_stars`, squiggle mark · Vignette + Grain |
| 5 | `pricing` · `pricing` | `pricing(p)` | Scene | title, subtitle, bullets (plan names), brand, accent, palette, duration, cta | `dotGrid` · three `pricing_card`s popping in, highlighted middle tier, popular badge, `anim_back_out` headline · Vignette + Grain |
| 6 | `logo_reveal` · `logo-reveal` | `logo_reveal(p)` / `logo_reveal_scene(p)` | Timeline / Scene | title, tagline, brand, accent, palette, duration, cta, logo | `meshGradient` + `dotMatrix` · `logo_m_gradient` squiggle with trim ring, `anim_swing_in` tagline, **white-bloom** transition to end card · Vignette + Grain |
| 7 | `event` · `event` | `event(p)` | Scene | title, subtitle, bullets (date, month, day), brand, accent, palette, duration, cta | `conicRays` · `calendar_grid` date card, `count_up` countdown tiles, `anim_back_out` headline, venue line · Vignette + Grain |
| 8 | `sale` · `sale` | `sale(p)` | Scene | title (offer), subtitle, bullets (chips), brand, accent, palette, duration, cta | `confetti` · spinning star burst, `anim_back_out` 158 px offer, `chip_row`, CTA · Pixel **Bloom** + Grain |
| 9 | `stats` · `stats` | `stats(p)` | Scene | title, subtitle, bullets (metric labels), brand, accent, palette, duration | `blueprintGrid` · `metric_card`s, `chart_anim` chart panel, `count_up` growth figure · Vignette + Grain |
| 10 | `onboarding` · `onboarding` | `onboarding(p)` | Scene | title, subtitle, bullets (step titles), brand, accent, palette, duration, cta | `dotGrid` · `stepper`, `progress_anim`, numbered step cards with glyphs · Vignette + Grain |
| 11 | `social_story` · `social-story` | `social_story(p)` | Scene **1080×1920** | title, subtitle, bullets (stickers), brand, accent, palette, duration, cta, logo | `meshGradient` vertical · safe-zone guide (top 200 / bottom 340 clear), `anim_elastic` 136 px title, rotated floating sticker pills, avatar + handle, CTA · Vignette + Grain |
| 12 | `integration` · `integration` | `integration(p)` | Scene | title, subtitle, brand, accent, palette, duration | `meshGradient` · `icons.orbit.orbit_marks` app tokens orbiting a hero squiggle, orbit ring, logo row · Vignette + Grain |

`registry.names()` lists the 12 kebab-case names; `registry.build(name, p)` returns the Scene
(`logo-reveal` returns its end-card Scene); `registry.timeline(name, p)` returns the Timeline
(`logo-reveal` is the two-shot bloom transition, the rest wrap their scene).

## Audio

Every template attaches a deterministic `AudioPlan` via `common.soundtrack(p, bpm)`: a soft bed,
an impact on each bar, off-beat ticks, a mid-point tick and a closing note — rendered to AAC by the
CLI. `logo-reveal`'s Timeline carries the plan for both shots. Pass `--muted` to skip audio.

## Gallery & showreel (`examples/templates-gallery`)

The example renders the labelled contact sheet, the ~20 s showreel, and any single template:

```sh
export PATH="$HOME/.blood/bin:$PATH"

# Labelled 4x3 contact sheet (1920x1240) of all 12 live frames at t = 2.0 s
blood run examples.templates_gallery.main -- sheet still --at 2.0 --out renders/BLMO-18/templates-sheet.png

# ~20 s showreel: 12 shots on a 120 BPM beat with transitions + audio
blood run examples.templates_gallery.main -- reel render --out renders/BLMO-18/templates-showreel.mp4

# Any single template (uses the normal CLI flags; logo-reveal renders its Timeline)
blood run examples.templates_gallery.main -- one sale still --at 2.0 --out renders/BLMO-18/sale.png
blood run examples.templates_gallery.main -- one logo-reveal render --out renders/BLMO-18/logo-reveal.mp4
```

Committed renders live under `renders/BLMO-18/` (contact sheet, showreel, and 12 single stills).

## Tests

`effects/templates/templates_tests.blood` — 8 tests: registry count/lookup, every template builds
with layers + audio, canvas sizes per template, props driving duration/palette, two-shot
logo-reveal timeline, typeanim/pixel usage, and deterministic render checks for the launch
template and the vertical story template.

```sh
blood check && blood test effects/templates/
```
