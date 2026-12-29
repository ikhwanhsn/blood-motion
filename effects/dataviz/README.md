# effects.dataviz — data-visualisation kit for Blood Motion

A pure (`caps: []`), deterministic, frame-pure kit of **35 animated builders** for product-film
data scenes: classic charts, radial and flow diagrams, grids, counters, gauges and stat cards. Every
builder builds on the Wave-1 `blood_motion` layer API, returns a **single `Layer` group centred on
the origin**, and is parameterised by data arrays, palette, size, typography and animation.

```blood
let sc = blood_motion.scene.scene(1280u64, 720u64, 60u64, 2.0)
let chart = effects.dataviz.bars.bar_chart(effects.dataviz.bars.BarChartOpts {
    labels: ["Q1", "Q2", "Q3", "Q4"],
    data: [42.0, 68.0, 54.0, 86.0],
    suffix: "k",
})
chart.move_to(640.0, 360.0)
sc.add(chart)
```

Compose any builder inside the product-UI card (`chart_card`) or standalone:

```blood
let bar = effects.dataviz.bars.bar_chart(effects.dataviz.bars.BarChartOpts { width: 620.0, height: 300.0 })
let card = effects.dataviz.cards.chart_card(effects.dataviz.cards.ChartCardOpts {
    width: 760.0, height: 430.0, title: "Signups", subtitle: "This week",
}, bar)
card.move_to(640.0, 400.0)
sc.add(card)
```

Because every builder returns a plain group centred on the origin, it can also be placed inside
any other card or `effects.uikit` surface (wrap the returned layers in a group at the same
position), scaled with `scale_to`, and offset with `move_to`. Add `start_at(t)` to delay an
entire animated widget; every entrance is keyed in the group's local time.

## Files

| File | Contents |
|---|---|
| `theme.blood` | palette constants, `series()`, `color_at()`, `grad()`, `grad_many()`, `heat_color()`, `fmt_number()`, `fmt_value()`, `group_digits()`, `txt()`, `txt_left()`, `rrect()`, `text_w()` |
| `geom.blood` | `polar()`, `arc_path()`, `sector_path()`, `ring_sector_path()`, `trapezoid_path()`, `bar_path()`, `nice_max()`, `tick_values()`, `map_clamped()`, `clamp01()`, `check_path()`, `arrow_path()` |
| `animate.blood` | track helpers: `grow_scale()`, `fade_in()`, `tween()`, `pop_in()`, `appear()`, `progress_at()`, `spring_progress_at()`, `count_value_at()` |
| `axes.blood` | Cartesian plot layout: `plot()`, `y_of()`, `band()`, `x_at()`, `grid_lines()`, `v_grid_lines()`, `band_labels()`, `point_labels()`, `fade_all()` |
| `bars.blood` | bar charts, grouped/stacked bars, comparison bars, ranking list |
| `lines.blood` | line, multi-line, area, sparkline, scatter, bubble |
| `radial.blood` | pie, donut, radial progress, percentage ring, gauge |
| `progress.blood` | progress bar, segmented progress, stacked progress, step progress |
| `counters.blood` | count-up counter, rolling odometer |
| `grid.blood` | heatmap, calendar heatmap, mini table, stat tiles, word-count tiles, sentiment tiles |
| `flows.blood` | funnel, pyramid, milestone timeline |
| `stats.blood` | KPI / stat card |
| `cards.blood` | rounded card frame, chart-in-card |
| `registry.blood` | `names()`, `count()`, `has(name)` |

## Conventions

- **Pure + deterministic.** No clock, no RNG, no host capabilities. Sampling a frame twice
  produces identical pixels.
- **Typography.** Text layers reference a font name from the `FontBook` (`"regular"`, `"bold"`,
  `"black"` in the bundled demos). Every builder accepts `font` (value/title face) and usually
  `label_font` (secondary face), plus sizes in pixels.
- **Colours.** Pass `colors: Vec<Rgba>` to override series/segment colours; an empty list uses
  the default indigo → violet → mint → amber → pink palette. `effects.dataviz.theme.series()`
  returns the default list.
- **Animation.** Every builder has `animate: bool = true` plus `delay`, `dur` (entrance
  duration), often `stagger` and `ease` (any `blood_motion.ease.Ease`, default `.OutExpo`).
  Set `animate: false` for static layouts. Set `start_at(t)` on the returned group to offset the
  whole sequence.
- **Sizing.** Chart builders use `width`/`height` as the full bounding box, centred on the
  origin. `text_w(content, px)` estimates text width for layout without a font file.

## Builder catalog (35)

### Bar family — `effects.dataviz.bars`

| Builder | Returns | Description |
|---|---|---|
| `barChart` → `bar_chart(BarChartOpts)` | `Layer` group | Vertical bars with rounded tops, grid, axis, value labels and category labels. Bars grow up from the baseline with a per-bar stagger. |
| `barChartH` → `bar_chart_h(BarChartOpts)` | `Layer` group | Horizontal rounded bars; category labels left, value labels right of each bar end; bars grow from the left. |
| `groupedBarChart` → `grouped_bar_chart(GroupedBarOpts)` | `Layer` group | `seriesCount` bars side by side per category, optional legend. |
| `stackedBarChart` → `stacked_bar_chart(GroupedBarOpts)` | `Layer` group | Segments stacked bottom-up per category with totals above each stack. |
| `comparisonBars` → `comparison_bars(ComparisonOpts)` | `Layer` group | Before/after paired horizontal bars per category with a coloured delta pill and legend. |
| `rankingList` → `ranking_list(RankingOpts)` | `Layer` group | Ranked rows: numbered badge, label, value, track and animated indicator bar. |

**`BarChartOpts`** — `data: [f32]` (default sample 5 values), `labels: [str]`,
`width: 560`, `height: 300`, `colors: [Rgba]`, `font: "bold"`, `label_font: "regular"`,
`label_size: 14`, `value_size: 13`, `show_values: true`, `show_axis: true`, `show_grid: true`,
`max_value: 0` (0 = auto nice max), `ticks: 4`, `bar_radius: 10`, `gap: 0.42` (fraction of band),
`decimals: 0`, `prefix`, `suffix`, `currency`, `animate: true`, `delay: 0`, `dur: 0.8`,
`stagger: 0.07`, `ease: .OutExpo`.

**`GroupedBarOpts`** — `values: [f32]` (flat, category-major: `values[category * seriesCount + series]`),
`categories: [str]`, `series_count: 2`, `series_names: [str]`, `width: 560`, `height: 300`,
`colors: [Rgba]`, `font`, `label_font`, `label_size: 14`, `value_size: 12`,
`show_values: false` (grouped) / `true` recommended (stacked totals), `show_grid: true`,
`show_axis: true`, `show_legend: true`, `max_value: 0`, `ticks: 4`, `gap: 0.3`, `decimals: 0`,
`prefix`, `suffix`, `currency`, `animate`, `delay`, `dur: 0.8`, `stagger: 0.05`, `ease`.

**`ComparisonOpts`** — `categories: [str]`, `before: [f32]`, `after: [f32]`, `width: 560`,
`height: 260`, `colors: [Rgba]` (`[0]` before, `[1]` after), `font`, `label_font`, `label_size: 14`,
`value_size: 13`, `show_values: true`, `show_legend: true`, `before_label: "Before"`,
`after_label: "After"`, `decimals: 0`, `prefix`, `suffix`, `currency`, `animate`, `delay`,
`dur: 0.8`, `stagger: 0.08`, `ease`.

**`RankingOpts`** — `labels: [str]`, `values: [f32]`, `width: 520`, `row_height: 54`,
`colors: [Rgba]` (per row), `font`, `label_font`, `label_size: 15`, `value_size: 14`,
`show_ranks: true`, `decimals: 0`, `prefix`, `suffix`, `currency`, `animate`, `delay`, `dur`,
`stagger: 0.08`, `ease`.

### Line family — `effects.dataviz.lines`

| Builder | Returns | Description |
|---|---|---|
| `lineChart` → `line_chart(LineChartOpts)` | `Layer` group | Single line drawn on with `TrimEnd`, gradient area wash, popping dots, optional value and x labels. |
| `multiLineChart` → `multi_line_chart(MultiLineOpts)` | `Layer` group | One trim-drawn line and dot set per series with legend, optional area wash and end labels. |
| `areaChart` → `area_chart(AreaChartOpts)` | `Layer` group | Gradient-filled area that scales up from the left baseline while the line draws on top. |
| `sparkline` → `sparkline(SparklineOpts)` | `Layer` group | Compact trimmed line with soft fill and an end dot; no axes. |
| `scatterChart` → `scatter_chart(ScatterOpts)` | `Layer` group | Dots popping in over a gridded axis with min/max x labels. |
| `bubbleChart` → `bubble_chart(BubbleOpts)` | `Layer` group | Translucent spring-popped bubbles sized by a third value. |

**`LineChartOpts`** — `data: [f32]`, `labels: [str]`, `width: 560`, `height: 300`,
`colors: [Rgba]`, `font`, `label_font`, `label_size: 14`, `value_size: 13`, `stroke_width: 3.5`,
`dot_radius: 5.5`, `show_values: false`, `show_dots: true`, `show_axis: true`, `show_grid: true`,
`show_x_labels: true`, `area: true`, `max_value: 0`, `ticks: 4`, `decimals: 0`, `prefix`, `suffix`,
`currency`, `animate`, `delay`, `dur: 1.0`, `stagger: 0.05`, `ease`, `pop_spring: .Snappy`.

**`MultiLineOpts`** (also used as the multi-series shape) — `values: [f32]` (flat, category-major),
`categories: [str]`, `series_count: 2`, `series_names: [str]`, `width: 560`, `height: 300`,
`colors: [Rgba]`, `font`, `label_font`, `label_size: 14`, `value_size: 12`, `stroke_width: 3.2`,
`dot_radius: 4.5`, `show_dots: true`, `show_axis`, `show_grid`, `show_x_labels`, `show_legend: true`,
`show_end_labels: false`, `area: false`, `max_value: 0`, `ticks: 4`, `decimals`, `prefix`, `suffix`,
`currency`, `animate`, `delay`, `dur: 1.0`, `stagger: 0.05`, `ease`, `pop_spring`.

**`AreaChartOpts`** — same core fields as `LineChartOpts` (`data`, `labels`, `width`, `height`,
`colors`, fonts/sizes, `stroke_width`, `dot_radius`, `show_values`, `show_dots`, `show_axis`,
`show_grid`, `show_x_labels`, `max_value`, `ticks`, number format, `animate`, `delay`, `dur: 0.9`,
`stagger`, `ease`, `pop_spring`) without the `area` toggle.

**`SparklineOpts`** — `data: [f32]`, `width: 180`, `height: 48`, `colors: [Rgba]`, `fill: true`,
`show_end_dot: true`, `stroke_width: 2.5`, `dot_radius: 4`, `animate`, `delay`, `dur: 0.8`, `ease`.

**`ScatterOpts`** — `xs: [f32]`, `ys: [f32]`, `labels: [str]`, `width: 560`, `height: 300`,
`colors: [Rgba]`, `font`, `label_font`, `label_size: 13`, `value_size: 12`, `dot_radius: 7`,
`show_labels: false`, `show_axis`, `show_grid`, `x_min: 0`, `x_max: 0`, `y_max: 0`, `ticks: 4`,
`decimals`, `animate`, `delay`, `dur: 0.8`, `stagger: 0.05`, `ease`, `pop_spring: .Bouncy`.

**`BubbleOpts`** — `xs: [f32]`, `ys: [f32]`, `sizes: [f32]`, `labels: [str]`, `width: 560`,
`height: 320`, `colors: [Rgba]`, `font`, `label_font`, `label_size: 12`, `min_radius: 10`,
`max_radius: 42`, `show_labels: true`, `show_axis`, `show_grid`, `x_max`, `y_max`, `ticks: 4`,
`decimals`, `animate`, `delay`, `dur`, `stagger: 0.07`, `ease`, `pop_spring: .Bouncy`.

### Radial family — `effects.dataviz.radial`

| Builder | Returns | Description |
|---|---|---|
| `pieChart` → `pie_chart(PieOpts)` | `Layer` group | Filled wedges sweeping clockwise one after another, percent labels on large slices, legend. |
| `donutChart` → `donut_chart(DonutOpts)` | `Layer` group | Thick stroked ring segments swept with trim, optional animated centre total, legend. |
| `radialProgress` → `radial_progress(RadialProgressOpts)` | `Layer` group | Track ring + gradient sweep arc + percentage counter + caption. |
| `percentageRing` → `percentage_ring(PercentageRingOpts)` | `Layer` group | Tick dial + thick gradient progress arc + centred percent + caption. |
| `gauge` → `gauge(GaugeOpts)` | `Layer` group | 270° speedometer with tick marks, sweep arc, rotating needle, hub and value counter. |

**`PieOpts`** — `values: [f32]`, `labels: [str]`, `width: 440`, `height: 300`, `radius: 100`,
`colors: [Rgba]`, `gap_deg: 1.5`, `start_angle: 0` (0 = 12 o'clock, clockwise), `show_percent: true`,
`show_legend: true`, `legend_decimals: 0`, `font: "bold"`, `label_font`, `label_size: 13`,
`animate`, `delay`, `dur: 0.8`, `stagger: 0.12`, `ease`.

**`DonutOpts`** — `values`, `labels`, `width: 440`, `height: 300`, `radius: 96`, `thickness: 30`,
`colors`, `gap_deg: 3`, `start_angle: 0`, `show_legend: true`, `legend_decimals: 0`,
`show_center: true`, `center_label: "Total"`, `center_value: 0` (0 = sum of values),
`center_decimals`, `center_prefix`, `center_suffix`, `center_currency`, `font: "black"`,
`label_font`, `label_size: 13`, `animate`, `delay`, `dur: 0.8`, `stagger: 0.12`, `ease`.

**`RadialProgressOpts`** — `value: 0.72`, `max: 1.0`, `radius: 80`, `thickness: 14`,
`colors: [Rgba]` (gradient stops), `track: TRACK`, `label: ""`, `show_percent: true`,
`percent_decimals: 0`, `font: "black"`, `label_font`, `label_size: 13`, `animate`, `delay`,
`dur: 0.9`, `ease`.

**`PercentageRingOpts`** — `percent: 72`, `radius: 74`, `thickness: 12`, `colors`, `track`,
`caption: "Completion"`, `show_ticks: true`, `tick_count: 36`, `font`, `label_font`,
`label_size: 13`, `animate`, `delay`, `dur: 0.9`, `ease`.

**`GaugeOpts`** — `value: 72`, `min: 0`, `max: 100`, `width: 340`, `height: 260`, `radius: 96`,
`thickness: 14`, `start_angle: -135`, `sweep_angle: 270`, `colors`, `track`, `ticks: 10`,
`show_ticks: true`, `show_needle: true`, `needle_color`, `label: ""`, `decimals: 0`, `prefix`,
`suffix`, `currency`, `font: "black"`, `label_font`, `value_size: 42`, `label_size: 13`,
`animate`, `delay`, `dur: 1.0`, `ease`.

### Progress family — `effects.dataviz.progress`

| Builder | Returns | Description |
|---|---|---|
| `progressBar` → `progress_bar(ProgressBarOpts)` | `Layer` group | Rounded track + gradient fill growing from the left, label and percentage counter. |
| `segmentedProgress` → `segmented_progress(SegmentedProgressOpts)` | `Layer` group | Pill segments filling one after another, partial final segment, label + percentage. |
| `stackedProgress` → `stacked_progress(StackedProgressOpts)` | `Layer` group | Multi-part stacked bar growing left to right with a dot legend and percentages. |
| `stepProgress` → `step_progress(StepProgressOpts)` | `Layer` group | Numbered step circles on a line, completed checks and highlighted current step. |

**`ProgressBarOpts`** — `value: 0.72`, `max: 1.0`, `width: 420`, `height: 18`, `colors`,
`track`, `label: ""`, `show_label: true`, `show_percent: true`, `percent_decimals: 0`,
`font: "bold"`, `label_font`, `label_size: 13`, `value_size: 15`, `animate`, `delay`,
`dur: 0.8`, `ease`.

**`SegmentedProgressOpts`** — same as above plus `segments: 10`, `gap: 6`.

**`StackedProgressOpts`** — `parts: [f32]`, `labels: [str]`, `width: 420`, `height: 18`,
`gap: 3`, `colors`, `track`, `show_legend: true`, `legend_decimals: 0`, `font`, `label_font`,
`label_size: 12`, `animate`, `delay`, `dur: 0.8`, `stagger: 0.12`, `ease`.

**`StepProgressOpts`** — `steps: [str]`, `current: 2` (zero-based index), `width: 640`, `colors`,
`font: "bold"`, `label_font`, `label_size: 13`, `radius: 16`, `show_check: true`,
`show_labels: true`, `animate`, `delay`, `dur: 0.8`, `stagger: 0.1`, `ease`.

### Counters — `effects.dataviz.counters`

| Builder | Returns | Description |
|---|---|---|
| `counter` → `counter(CounterOpts)` | `Layer` group | Count-up number built from pre-sampled formatted text layers (frame-pure). Supports ease or spring, fixed decimals, prefix, currency, suffix and thousands grouping. |
| `odometer` → `odometer(OdometerOpts)` | `Layer` group | Rolling digit wheels with vertical slide + soft cross-fade; commas, decimals, prefix/currency and suffix are static. |

**`CounterOpts`** — `value: 1280`, `from: 0`, `decimals: 0`, `prefix: ""`, `suffix: ""`,
`currency: ""`, `grouping: true`, `size: 64`, `font: "black"`, `color: INK`, `duration: 1.0`,
`delay: 0`, `ease: .OutExpo`, `spring: Option<Spring> = .None` (e.g. `.Some(blood_motion.ease.BOUNCY)`),
`sample_fps: 30`, `animate: true`.

**`OdometerOpts`** — `value: 12840`, `from: 0`, `decimals: 0`, `prefix`, `suffix`,
`currency: ""`, `grouping: true`, `size: 72`, `font: "black"`, `color: INK`, `duration: 1.2`,
`delay: 0`, `ease: .OutExpo`, `animate: true`.

### Grid & tables — `effects.dataviz.grid`

| Builder | Returns | Description |
|---|---|---|
| `heatmap` → `heatmap(HeatmapOpts)` | `Layer` group | Rounded cells coloured by a three-stop value scale, popping in row-major, optional row/col labels and cell values. |
| `calendarHeatmap` → `calendar_heatmap(CalendarHeatmapOpts)` | `Layer` group | 7-row week grid with month/weekday labels and a Less → More legend, popping in column by column. |
| `miniTable` → `mini_table(MiniTableOpts)` | `Layer` group | Rounded panel, header strip, zebra rows, right-aligned numeric columns, row-by-row entrance. |
| `statTiles` → `stat_tiles(TileOpts)` | `Layer` group | Generic row of rounded stat tiles with count-up values and optional dots / bottom bars. |
| `wordCountTiles` → `word_count_tiles(TileOpts)` | `Layer` group | Preset: Words / Sentences / Reading time tiles. |
| `sentimentTiles` → `sentiment_tiles(TileOpts)` | `Layer` group | Preset: Positive / Neutral / Negative percentage tiles with coloured bars. |

**`HeatmapOpts`** — `values: [f32]` (row-major), `rows: 5`, `cols: 8`, `row_labels: [str]`,
`col_labels: [str]`, `cell: 34`, `gap: 6`, `radius: 7`, `colors: [Rgba]` (low, mid, high),
`show_values: false`, `value_size: 10`, `font`, `label_font`, `label_size: 12`, `animate`,
`delay`, `dur: 0.5`, `stagger: 0.025`, `ease`, `pop_spring: .Snappy`.

**`CalendarHeatmapOpts`** — `values: [f32]` (`weeks * 7`, week-major), `weeks: 16`, `cell: 18`,
`gap: 4`, `radius: 4`, `colors` (low, mid, high), `month_labels: [str]`, `weekday_labels: [str]`
(7 slots, empty strings skip), `label_font`, `label_size: 11`, `show_legend: true`,
`legend_low: "Less"`, `legend_high: "More"`, `animate`, `delay`, `dur: 0.5`, `stagger: 0.03`,
`ease`, `pop_spring`.

**`MiniTableOpts`** — `headers: [str]`, `cells: [str]` (flat row-major), `cols: 3`,
`col_widths: [f32]`, `right_cols: [u64]`, `surface`, `header_bg`, `alt_bg`, `border`,
`text_color`, `muted_color`, `font: "bold"`, `cell_font: "regular"`, `label_size: 13`,
`row_height: 36`, `pad: 14`, `radius: 14`, `width: 520`, `show_header: true`, `zebra: true`,
`animate`, `delay`, `dur: 0.5`, `stagger: 0.06`, `ease`.

**`TileOpts`** — `values: [f32]`, `labels: [str]`, `suffixes: [str]`, `decimals: 0`,
`tile_w: 168`, `tile_h: 112`, `gap: 14`, `radius: 20`, `colors`, `surface`, `border`,
`font: "black"`, `label_font`, `value_size: 34`, `label_size: 13`, `show_bars: false`,
`show_dots: true`, `animate: true`, `duration: 1.0`, `delay`, `stagger: 0.1`, `ease`,
`pop_spring: .Snappy`.

### Flows & sequences — `effects.dataviz.flows`

| Builder | Returns | Description |
|---|---|---|
| `funnelChart` → `funnel_chart(FunnelOpts)` | `Layer` group | Tapering trapezoid stages sized by value with label, value and share of the top stage, popping top to bottom. |
| `pyramidChart` → `pyramid_chart(PyramidOpts)` | `Layer` group | Stacked hierarchy levels, widest at the bottom, with labels inside and values beside the base. |
| `timeline` → `timeline(TimelineOpts)` | `Layer` group | Roadmap: connector line drawn left to right, popping milestone markers, alternating date/label above and below. |

**`FunnelOpts`** — `labels: [str]`, `values: [f32]`, `width: 520`, `height: 320`, `gap: 8`,
`colors`, `font: "bold"`, `label_font`, `label_size: 14`, `value_size: 13`, `show_values: true`,
`show_percent: true`, `decimals: 0`, `suffix: ""`, `animate`, `delay`, `dur: 0.7`,
`stagger: 0.1`, `ease`, `pop_spring: .Snappy`.

**`PyramidOpts`** — same fields as `FunnelOpts` without `show_percent`.

**`TimelineOpts`** — `milestones: [str]`, `dates: [str]`, `descriptions: [str]`, `width: 720`,
`height: 200`, `colors`, `font: "bold"`, `label_font`, `label_size: 15`, `date_size: 12`,
`desc_size: 11`, `dot_radius: 10`, `active: -1` (`i64` index to highlight, -1 = none),
`show_dates: true`, `show_descriptions: true`, `animate`, `delay`, `dur: 1.0`, `stagger: 0.18`,
`ease`, `pop_spring: .Bouncy`.

### Stat cards & product UI — `effects.dataviz.stats`, `effects.dataviz.cards`

| Builder | Returns | Description |
|---|---|---|
| `statCard` → `stat_card(StatCardOpts)` | `Layer` group | KPI card: rounded white surface with soft shadow, label, big count-up value, delta pill (up/down arrow) and optional sparkline. |
| `cardFrame` → `card_frame(CardFrameOpts)` | `Vec<Layer>` | Standalone rounded card frame: `[surface (with shadow), subtitle?, title?]` centred on the origin. |
| `chartCard` → `chart_card(ChartCardOpts, chart)` | `Layer` group | Hosts any builder inside a rounded white card with header and soft shadow; chart is centred below the header. |

**`StatCardOpts`** — `label: "Monthly active users"`, `value: 48200`, `from_value: 0`,
`decimals: 0`, `prefix`, `suffix`, `currency`, `grouping: true`, `delta: 12.4`,
`delta_suffix: "%"`, `trend_up: true`, `show_delta: true`, `width: 320`, `height: 176`,
`radius: 26`, `pad: 22`, `colors`, `surface: SURFACE`, `border: true`, `border_color: LINE`,
`shadow: true`, `font: "black"`, `label_font`, `value_size: 44`, `label_size: 14`,
`delta_size: 12`, `spark: [f32]`, `show_spark: false`, `duration: 1.1`, `delay`, `ease`,
`animate`, `pop_spring: .Snappy`.

**`CardFrameOpts`** — `width: 520`, `height: 340`, `radius: 28`, `title: ""`, `subtitle: ""`,
`title_size: 20`, `subtitle_size: 13`, `pad: 28`, `surface`, `border: true`, `border_color`,
`shadow: true`, `shadow_opacity: 0.16`, `font: "bold"`, `body_font: "regular"`, `animate`,
`delay`, `dur: 0.5`, `pop_spring: .Snappy`.

**`ChartCardOpts`** — same style fields plus `header: 82` (reserved header height).
Call signature: `chart_card(opts, chart: Layer) -> Layer`.

## Registry

`effects.dataviz.registry.names()` lists all 35 builder names (`barChart`, `barChartH`,
`groupedBarChart`, `stackedBarChart`, `comparisonBars`, `rankingList`, `lineChart`,
`multiLineChart`, `areaChart`, `sparkline`, `scatterChart`, `bubbleChart`, `pieChart`,
`donutChart`, `radialProgress`, `percentageRing`, `gauge`, `progressBar`, `segmentedProgress`,
`stackedProgress`, `stepProgress`, `counter`, `odometer`, `statCard`, `statTiles`,
`wordCountTiles`, `sentimentTiles`, `heatmap`, `calendarHeatmap`, `miniTable`, `funnelChart`,
`pyramidChart`, `timeline`, `chartCard`, `cardFrame`). `has(name)` matches case- and
separator-insensitively (`"donut-chart"`).

## Tests and gallery

```sh
blood check
blood test effects/dataviz      # 49 behavioural + render tests

# 35-builder labelled contact sheet (1280x1876, rendered at frame 75)
blood run examples.datavizgallery.main -- sheet --out renders/dataviz-contact-sheet.png

# 9.8 s, 1280x720@30 MP4 animating eight composed product-UI shots
blood run examples.datavizgallery.main -- render --out renders/dataviz-showcase.mp4
```

Test files: `theme_geom_tests.blood`, `bars_tests.blood`, `lines_tests.blood`,
`radial_tests.blood`, `progress_tests.blood`, `grid_tests.blood`, `flows_tests.blood`,
`stats_cards_tests.blood` and `render_tests.blood` (real raster checks for growth, arcs, trim
draw-on, card surface and soft shadow, plus determinism).
