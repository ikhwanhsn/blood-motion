# Catalogue coverage audit (Wave 5)

Audit of the two research catalogues against `main` before and after the Wave 5 `effects/extras` + `effects/extras_fx` packages (thread BLMO-22).

- **BLMO-4 effect catalog**: 330 numbered effects across 13 categories (172 Easy / 121 Medium / 37 Hard).
- **BLMO-2 reference primitives**: 98 named Muse-ad primitives.
- **BLMO-2 asset catalog**: 85 asset entries.

Status legend: ✅ implemented and callable by name · ◐ partial (a close mechanism exists, not the full behaviour) · ❌ missing.

## 1. BLMO-4 effect catalog — before vs after

| | Before | After | Delta |
|---|---|---|---|
| ✅ Implemented | 140 | 228 | +88 |
| ◐ Partial | 44 | 44 | +0 |
| ❌ Missing | 146 | 58 | -88 |

By difficulty (after):

| Difficulty | Items | ✅ | ◐ | ❌ |
|---|---|---|---|---|
| Easy | 172 | 150 | 17 | 5 |
| Medium | 121 | 77 | 23 | 21 |
| Hard | 37 | 1 | 4 | 32 |

Wave 5 added **84 new named effects** (70 layer-level in `effects.extras`, 14 pure framebuffer ops in `effects.extras_fx`), covering 88 previously-missing catalog entries and 0 duplicates (aliases listed in §4).

Key: **Wave 5** column names the new module when this audit filled the gap.

### A. Text / Typography

| # | Item | Diff. | Before | Before impl | After | Wave 5 |
|---|---|---|---|---|---|---|
| 1 | Typewriter | Easy | ✅ covered | typeanim.typewriter_caret | ✅ covered | — |
| 2 | Word-by-word fade & rise | Easy | ✅ covered | blood_motion.api.anim_words_rise | ✅ covered | — |
| 3 | Per-character stagger | Easy | ✅ covered | blood_motion.api.anim_rise | ✅ covered | — |
| 4 | Character cascade drop | Medium | ✅ covered | typeanim.anim_drop_in | ✅ covered | — |
| 5 | Scramble decode | Medium | ✅ covered | typeanim.scramble_text | ✅ covered | — |
| 6 | Masked line reveal | Easy | ◐ partial | typeanim.masked_slide_up (word-level) | ◐ partial | — |
| 7 | Tracking-in | Easy | ✅ covered | typeanim.tracking_in | ✅ covered | — |
| 8 | Title card stack | Easy | ❌ missing | — | ✅ covered | extras.title_stack |
| 9 | Kinetic headline punch | Medium | ◐ partial | typeanim.anim_word_pop | ◐ partial | — |
| 10 | Text on path | Medium | ❌ missing | — | ✅ covered | extras.text_on_path |
| 11 | Text on arc | Medium | ✅ covered | typeanim.arc_text | ✅ covered | — |
| 12 | Wave text | Easy | ✅ covered | blood_motion.api.anim_wave | ✅ covered | — |
| 13 | Elastic bounce | Medium | ✅ covered | typeanim.anim_elastic | ✅ covered | — |
| 14 | 3D character flip | Medium | ❌ missing | — | ❌ missing | — |
| 15 | Text morph | Hard | ❌ missing | — | ❌ missing | — |
| 16 | Variable font animation | Medium | ❌ missing | (engine has no variable font support) | ❌ missing | — |
| 17 | Outline-to-fill | Medium | ✅ covered | typeanim.outline_text | ✅ covered | — |
| 18 | Marker highlight | Easy | ❌ missing | — | ✅ covered | extras.marker_highlight |
| 19 | Underline draw | Easy | ✅ covered | typeanim.underline_reveal | ✅ covered | — |
| 20 | Strikethrough wipe | Easy | ❌ missing | — | ✅ covered | extras.strikethrough |
| 21 | Split-flap | Medium | ✅ covered | typeanim.split_flap | ✅ covered | — |
| 22 | Matrix rain | Medium | ❌ missing | — | ✅ covered | extras.matrix_rain |
| 23 | Blur-in focus pull | Easy | ❌ missing | — | ✅ covered | extras.blur_in |
| 24 | Glitch text | Medium | ◐ partial | pixel.glitch (post, not glyph-specific) | ◐ partial | — |
| 25 | Liquid text | Hard | ❌ missing | — | ❌ missing | — |
| 26 | Neon flicker | Medium | ❌ missing | — | ✅ covered | extras.neon_flicker |
| 27 | Chrome bevel | Medium | ◐ partial | pixel.bevel + typeanim.gradient_text | ◐ partial | — |
| 28 | 3D extruded text | Hard | ✅ covered | typeanim.extrude3d | ✅ covered | — |
| 29 | Number counter | Easy | ✅ covered | typeanim.count_up | ✅ covered | — |
| 30 | Odometer roll | Medium | ✅ covered | dataviz.counters.odometer | ✅ covered | — |
| 31 | Stat count-up | Easy | ✅ covered | dataviz.counters + stat_card | ✅ covered | — |
| 32 | Marquee ticker | Easy | ✅ covered | captions.ticker_tape | ✅ covered | — |
| 33 | Lower third | Easy | ✅ covered | captions.lower_third | ✅ covered | — |
| 34 | Word carousel | Medium | ❌ missing | — | ✅ covered | extras.word_carousel |
| 35 | Text explode | Medium | ❌ missing | — | ✅ covered | extras.text_explode |
| 36 | Gravity text | Hard | ❌ missing | — | ❌ missing | — |
| 37 | Handwriting reveal | Medium | ◐ partial | typeanim.outline_text + icons.squiggle draw | ◐ partial | — |
| 38 | Karaoke caption highlight | Medium | ✅ covered | captions.karaoke + typeanim.karaoke_captions | ✅ covered | — |
| 39 | Word emphasis pop | Easy | ✅ covered | typeanim.anim_word_pop + captions.word_pop | ✅ covered | — |
| 40 | Gradient sheen sweep | Easy | ✅ covered | typeanim.shimmer_text | ✅ covered | — |
| 41 | Text mask-fill | Medium | ✅ covered | typeanim.text_mask | ✅ covered | — |
| 42 | Terminal typing | Medium | ✅ covered | typeanim.terminal | ✅ covered | — |
| 43 | Text match-cut | Hard | ❌ missing | — | ❌ missing | — |
| 44 | Sticker text pop | Medium | ❌ missing | — | ✅ covered | extras.sticker_pop |

### B. Shape / Draw

| # | Item | Diff. | Before | Before impl | After | Wave 5 |
|---|---|---|---|---|---|---|
| 45 | Trim path draw-on | Easy | ✅ covered | core trim paths (TrimStart/End/Offset) | ✅ covered | — |
| 46 | Dashed marquee | Easy | ❌ missing | — | ✅ covered | extras.dashed_marquee |
| 47 | Stroke-to-fill | Medium | ◐ partial | typeanim.outline_text (text only) | ◐ partial | — |
| 48 | Shape morph | Hard | ❌ missing | — | ❌ missing | — |
| 49 | Blob morph | Medium | ◐ partial | backgrounds.mesh_gradient blobs (no morph) | ◐ partial | — |
| 50 | Radial repeater | Easy | ❌ missing | — | ✅ covered | extras.radial_repeater |
| 51 | Grid repeater | Easy | ❌ missing | — | ✅ covered | extras.grid_repeater |
| 52 | Corner-radius morph | Easy | ❌ missing | — | ✅ covered | extras.corner_radius_morph (stepped) |
| 53 | Rect-to-pill expand | Easy | ❌ missing | — | ✅ covered | extras.rect_to_pill (stepped) |
| 54 | Radial line burst | Easy | ✅ covered | motion.streaks / click_burst | ✅ covered | — |
| 55 | Star pop | Easy | ❌ missing | — | ✅ covered | extras.star_pop |
| 56 | Spirograph draw | Medium | ❌ missing | — | ✅ covered | extras.spirograph |
| 57 | Sine wave line | Easy | ❌ missing | — | ✅ covered | extras.sine_wave_line |
| 58 | Scribble draw | Easy | ❌ missing | — | ✅ covered | extras.scribble |
| 59 | Path follower | Medium | ✅ covered | motion.bezier.path_follow | ✅ covered | — |
| 60 | Progress ring | Easy | ✅ covered | dataviz.radial_progress / percentage_ring | ✅ covered | — |
| 61 | Progress bar | Easy | ✅ covered | uikit.progress_bar / dataviz.progress_bar | ✅ covered | — |
| 62 | Liquid fill | Medium | ❌ missing | — | ✅ covered | extras.liquid_fill |
| 63 | Boolean morph | Hard | ❌ missing | — | ❌ missing | — |
| 64 | Ripple rings | Easy | ✅ covered | motion.ripple_rings | ✅ covered | — |
| 65 | Dot grid pulse | Easy | ❌ missing | — | ✅ covered | extras.dot_grid_pulse |
| 66 | Shape shatter | Hard | ❌ missing | — | ❌ missing | — |
| 67 | Squash & stretch | Medium | ✅ covered | motion.squash_stretch | ✅ covered | — |
| 68 | Line boil | Medium | ◐ partial | motion.jiggle (whole-layer jitter) | ◐ partial | — |
| 69 | Dotted path draw | Easy | ❌ missing | — | ✅ covered | extras.dotted_path |
| 70 | Isometric stack | Medium | ❌ missing | — | ✅ covered | extras.isometric_stack |
| 71 | Conic sector reveal | Easy | ❌ missing | — | ✅ covered | extras.conic_sector |
| 72 | Jelly wobble | Medium | ✅ covered | motion.wobble / jiggle | ✅ covered | — |
| 73 | Icon shape morph | Medium | ❌ missing | — | ❌ missing | — |

### C. Masks / Reveals

| # | Item | Diff. | Before | Before impl | After | Wave 5 |
|---|---|---|---|---|---|---|
| 74 | Alpha matte reveal | Easy | ✅ covered | pixel.alphaMatte | ✅ covered | — |
| 75 | Luma matte wipe | Easy | ✅ covered | pixel.lumaMatte + transitions luma-wipe | ✅ covered | — |
| 76 | Text-as-mask | Medium | ✅ covered | typeanim.text_mask | ✅ covered | — |
| 77 | Shape mask wipe | Easy | ✅ covered | transitions shape wipes + reveals | ✅ covered | — |
| 78 | Linear edge wipe | Easy | ✅ covered | timeline.wipe + reveals.mask-wipe-x | ✅ covered | — |
| 79 | Clock / radial wipe | Easy | ✅ covered | transitions.clock-wipe | ✅ covered | — |
| 80 | Venetian blinds | Easy | ◐ partial | transitions.stripes-wipe | ◐ partial | — |
| 81 | Curtain split | Easy | ✅ covered | transitions.curtain | ✅ covered | — |
| 82 | Paper tear reveal | Medium | ❌ missing | — | ❌ missing | — |
| 83 | Brush stroke reveal | Medium | ❌ missing | — | ❌ missing | — |
| 84 | Ink bleed reveal | Hard | ❌ missing | — | ❌ missing | — |
| 85 | Noise dissolve | Medium | ✅ covered | pixel.noiseDissolve | ✅ covered | — |
| 86 | Grid tile reveal | Easy | ◐ partial | transitions.checkerboard-wipe | ◐ partial | — |
| 87 | Page curl | Hard | ◐ partial | transitions.page-flip | ◐ partial | — |
| 88 | Liquid reveal | Hard | ❌ missing | — | ❌ missing | — |
| 89 | Image-in-shape card | Easy | ◐ partial | layer image + corner mask | ◐ partial | — |
| 90 | Gradient mask fade | Easy | ◐ partial | mask feather (no gradient mask) | ◐ partial | — |
| 91 | Spotlight mask | Easy | ✅ covered | motion.spotlight_follow | ✅ covered | — |

### D. Transitions

| # | Item | Diff. | Before | Before impl | After | Wave 5 |
|---|---|---|---|---|---|---|
| 92 | Cross dissolve | Easy | ✅ covered | timeline.fade | ✅ covered | — |
| 93 | Dip to colour | Easy | ✅ covered | timeline.dip | ✅ covered | — |
| 94 | Push | Easy | ✅ covered | timeline.slide(push) / push-* | ✅ covered | — |
| 95 | Slide over | Easy | ✅ covered | timeline.slide(push:false) | ✅ covered | — |
| 96 | Whip pan | Medium | ✅ covered | transitions.whip-pan | ✅ covered | — |
| 97 | Zoom through | Medium | ✅ covered | transitions.zoom-through | ✅ covered | — |
| 98 | Zoom out | Easy | ❌ missing | — | ✅ covered | extras.zoom_out |
| 99 | Directional blur | Easy | ❌ missing | — | ✅ covered | extras.directional_blur |
| 100 | Spin | Medium | ❌ missing | — | ❌ missing | — |
| 101 | Card flip | Medium | ❌ missing | — | ❌ missing | — |
| 102 | Cube rotate | Hard | ❌ missing | — | ❌ missing | — |
| 103 | Page roll | Hard | ◐ partial | transitions.page-flip | ◐ partial | — |
| 104 | Iris wipe | Easy | ✅ covered | transitions.iris-wipe | ✅ covered | — |
| 105 | Clock wipe | Easy | ✅ covered | transitions.clock-wipe | ✅ covered | — |
| 106 | Diagonal wipe | Easy | ✅ covered | transitions.diagonal-wipe | ✅ covered | — |
| 107 | Blinds wipe | Easy | ◐ partial | transitions.stripes-wipe | ◐ partial | — |
| 108 | Curtain close-open | Easy | ✅ covered | transitions.curtain | ✅ covered | — |
| 109 | Liquid morph | Hard | ❌ missing | — | ❌ missing | — |
| 110 | Paint swipe | Medium | ❌ missing | — | ❌ missing | — |
| 111 | Glitch cut | Medium | ✅ covered | transitions.glitch-dissolve | ✅ covered | — |
| 112 | VHS static | Medium | ◐ partial | pixel.vhsWobble (no transition) | ◐ partial | — |
| 113 | Film burn / light leak | Medium | ✅ covered | transitions.light-leak-wipe | ✅ covered | — |
| 114 | Exposure flash | Easy | ✅ covered | transitions.flash-white | ✅ covered | — |
| 115 | Camera shutter | Medium | ❌ missing | — | ❌ missing | — |
| 116 | Pixelate transition | Easy | ✅ covered | transitions.pixel-dissolve | ✅ covered | — |
| 117 | Luma matte transition | Medium | ✅ covered | transitions.luma-wipe | ✅ covered | — |
| 118 | Match cut | Hard | ❌ missing | — | ❌ missing | — |
| 119 | Book flip | Medium | ◐ partial | transitions.page-flip | ◐ partial | — |
| 120 | Broken glass | Hard | ❌ missing | — | ❌ missing | — |
| 121 | Swipe-up scroll | Easy | ❌ missing | — | ✅ covered | extras.swipe_up |
| 122 | Parallax push | Medium | ✅ covered | transitions.parallax-push | ✅ covered | — |
| 123 | Letterbox close | Easy | ❌ missing | — | ❌ missing | — |
| 124 | Light-streak wipe | Medium | ✅ covered | transitions.light-leak-wipe | ✅ covered | — |
| 125 | Logo-shape wipe | Medium | ◐ partial | transitions.star-wipe | ◐ partial | — |
| 126 | Grid flip | Medium | ❌ missing | — | ❌ missing | — |
| 127 | Gradient sweep | Easy | ✅ covered | transitions.gradient-sweep | ✅ covered | — |
| 128 | Speed-ramp cut | Medium | ❌ missing | — | ✅ covered | extras.speed_ramp |

### E. Camera / 3D

| # | Item | Diff. | Before | Before impl | After | Wave 5 |
|---|---|---|---|---|---|---|
| 129 | Camera orbit | Medium | ◐ partial | motion.orbit (layers, not camera) | ◐ partial | — |
| 130 | Dolly in/out | Medium | ✅ covered | motion.dolly_zoom / push_in | ✅ covered | — |
| 131 | Truck / pan | Easy | ✅ covered | motion.pan | ✅ covered | — |
| 132 | Crane / pedestal | Easy | ✅ covered | motion.pan.tilt | ✅ covered | — |
| 133 | Dutch roll | Easy | ✅ covered | motion.dutch_rotate | ✅ covered | — |
| 134 | Camera shake | Easy | ✅ covered | motion.cameraShake | ✅ covered | — |
| 135 | Handheld drift | Easy | ✅ covered | motion.handheldDrift | ✅ covered | — |
| 136 | Crash zoom | Easy | ❌ missing | — | ✅ covered | extras.crash_zoom |
| 137 | Rack focus | Medium | ✅ covered | motion.rackFocus | ✅ covered | — |
| 138 | 2.5D parallax | Easy | ✅ covered | motion.parallax | ✅ covered | — |
| 139 | Layer 3D rotation | Medium | ❌ missing | — | ❌ missing | — |
| 140 | 3D card flip | Medium | ❌ missing | — | ❌ missing | — |
| 141 | 3D cube / box | Hard | ❌ missing | — | ❌ missing | — |
| 142 | Isometric projection | Medium | ◐ partial | extras.isometric_stack (isometric layers) | ◐ partial | — |
| 143 | Z-space fly-through | Medium | ◐ partial | motion.zoomThrough / dollyZoom | ◐ partial | — |
| 144 | 3D extrude & bevel | Hard | ◐ partial | typeanim.extrude3d (pseudo-3D) | ◐ partial | — |
| 145 | Mesh warp / bend | Hard | ❌ missing | — | ❌ missing | — |
| 146 | 3D ribbon / tube | Hard | ❌ missing | — | ❌ missing | — |
| 147 | Camera spline path | Medium | ◐ partial | motion.bezier.path_follow (layer path) | ◐ partial | — |
| 148 | Tilt-shift | Easy | ❌ missing | — | ❌ missing | — |
| 149 | Portal reveal | Medium | ❌ missing | — | ❌ missing | — |
| 150 | Floor reflection | Easy | ❌ missing | — | ❌ missing | — |
| 151 | God rays | Medium | ❌ missing | — | ✅ covered | extras.god_rays |

### F. Particles

| # | Item | Diff. | Before | Before impl | After | Wave 5 |
|---|---|---|---|---|---|---|
| 152 | Dust motes | Easy | ✅ covered | motion.dust | ✅ covered | — |
| 153 | Confetti burst | Medium | ✅ covered | motion.confetti | ✅ covered | — |
| 154 | Sparkle twinkles | Easy | ✅ covered | motion.sparkle | ✅ covered | — |
| 155 | Fire | Hard | ❌ missing | — | ❌ missing | — |
| 156 | Smoke | Medium | ❌ missing | — | ✅ covered | extras.smoke |
| 157 | Snow | Easy | ✅ covered | motion.snow | ✅ covered | — |
| 158 | Rain | Medium | ✅ covered | motion.rain | ✅ covered | — |
| 159 | Embers | Medium | ❌ missing | — | ✅ covered | extras.embers |
| 160 | Liquid splash | Hard | ❌ missing | — | ❌ missing | — |
| 161 | Bubbles | Medium | ✅ covered | motion.bubbles | ✅ covered | — |
| 162 | Glitter dust | Easy | ✅ covered | motion.sparkle + dust | ✅ covered | — |
| 163 | Orbit particles | Easy | ✅ covered | motion.orbit_dots | ✅ covered | — |
| 164 | Starfield warp | Easy | ❌ missing | — | ✅ covered | extras.starfield_warp |
| 165 | Particle trail | Easy | ❌ missing | — | ✅ covered | extras.particle_trail |
| 166 | Vortex spiral | Medium | ❌ missing | — | ✅ covered | extras.vortex_spiral |
| 167 | Logo assembly | Hard | ❌ missing | — | ❌ missing | — |
| 168 | Explosion debris | Medium | ◐ partial | motion.shapes_burst / click_burst | ◐ partial | — |
| 169 | Magic swirl | Medium | ❌ missing | — | ✅ covered | extras.magic_swirl |
| 170 | Paper streamers | Medium | ❌ missing | — | ✅ covered | extras.paper_streamers |
| 171 | Flow field | Hard | ◐ partial | motion.drift_field | ◐ partial | — |
| 172 | Sand dissolve | Hard | ❌ missing | — | ❌ missing | — |
| 173 | Pixel dispersal | Medium | ✅ covered | pixel.particleDissolve | ✅ covered | — |
| 174 | Balloon release | Easy | ❌ missing | — | ✅ covered | extras.balloon_release |
| 175 | Firefly swarm | Medium | ✅ covered | motion.fireflies | ✅ covered | — |
| 176 | Plexus network | Medium | ❌ missing | — | ✅ covered | extras.plexus_network |
| 177 | Cursor spark trail | Easy | ❌ missing | — | ✅ covered | extras.cursor_spark_trail |
| 178 | Particle reassemble reveal | Hard | ❌ missing | — | ❌ missing | — |

### G. Glitch / Distortion

| # | Item | Diff. | Before | Before impl | After | Wave 5 |
|---|---|---|---|---|---|---|
| 179 | RGB split | Easy | ✅ covered | pixel.chromaDirectional / chromaRadial + PostFx.Chroma | ✅ covered | — |
| 180 | Slice displacement | Easy | ✅ covered | pixel.glitch | ✅ covered | — |
| 181 | Block glitch | Medium | ✅ covered | pixel.glitch | ✅ covered | — |
| 182 | Datamosh | Hard | ❌ missing | — | ❌ missing | — |
| 183 | Scanlines | Easy | ✅ covered | pixel.scanlines + backgrounds.scanlines | ✅ covered | — |
| 184 | CRT curvature | Medium | ❌ missing | — | ✅ covered | extras_fx.crt_curvature |
| 185 | VHS tracking | Medium | ◐ partial | pixel.vhsWobble | ◐ partial | — |
| 186 | TV static | Easy | ❌ missing | — | ✅ covered | extras_fx.tv_static |
| 187 | Interference bars | Easy | ❌ missing | — | ✅ covered | extras_fx.interference_bars |
| 188 | Pixel sorting | Hard | ❌ missing | — | ❌ missing | — |
| 189 | Ripple distortion | Easy | ✅ covered | pixel.ripple | ✅ covered | — |
| 190 | Liquify bulge / pinch | Medium | ❌ missing | — | ✅ covered | extras_fx.bulge_pinch |
| 191 | Twirl | Medium | ❌ missing | — | ✅ covered | extras_fx.twirl |
| 192 | Displacement map | Medium | ✅ covered | pixel.displace | ✅ covered | — |
| 193 | Heat haze | Easy | ❌ missing | — | ✅ covered | extras_fx.heat_haze |
| 194 | Fisheye | Easy | ❌ missing | — | ✅ covered | extras_fx.fisheye |
| 195 | Kaleidoscope | Easy | ❌ missing | — | ✅ covered | extras_fx.kaleidoscope |
| 196 | Slit-scan | Hard | ❌ missing | — | ❌ missing | — |
| 197 | Zoom blur | Easy | ✅ covered | pixel.zoomBlur | ✅ covered | — |
| 198 | Echo feedback | Medium | ❌ missing | — | ✅ covered | extras_fx.echo_feedback |
| 199 | Mosaic pixelate | Easy | ✅ covered | pixel.pixelate | ✅ covered | — |
| 200 | Edge glow | Medium | ◐ partial | pixel.edgeDetect + bloom | ◐ partial | — |
| 201 | Halftone | Medium | ✅ covered | pixel.halftone + backgrounds.halftone | ✅ covered | — |
| 202 | ASCII render | Medium | ❌ missing | — | ✅ covered | extras_fx.ascii_render |
| 203 | CRT power on/off | Easy | ◐ partial | transitions.collapse-to-dot | ◐ partial | — |
| 204 | Watercolour edge | Hard | ❌ missing | — | ❌ missing | — |

### H. Colour / Grading

| # | Item | Diff. | Before | Before impl | After | Wave 5 |
|---|---|---|---|---|---|---|
| 205 | LUT / film emulation | Easy | ◐ partial | pixel.colorMatrix (3x4 only) | ◐ partial | — |
| 206 | Palette shift | Easy | ◐ partial | uikit/background palette swaps | ◐ partial | — |
| 207 | Gradient map / duotone | Easy | ✅ covered | pixel.duotone / tritone | ✅ covered | — |
| 208 | Colour adjust | Easy | ✅ covered | pixel.saturation / brightness / contrast | ✅ covered | — |
| 209 | Hue rotate | Easy | ✅ covered | pixel.hueShift | ✅ covered | — |
| 210 | Negative flash | Easy | ❌ missing | — | ✅ covered | extras_fx.invert_hit |
| 211 | Curves / levels | Medium | ✅ covered | pixel.curves / levels | ✅ covered | — |
| 212 | Vignette | Easy | ✅ covered | PostFx.Vignette + pixel.softVignette | ✅ covered | — |
| 213 | Bloom / glow | Easy | ✅ covered | PostFx.Glow + pixel.bloom | ✅ covered | — |
| 214 | Colour wipe | Easy | ❌ missing | — | ✅ covered | extras_fx.color_wipe |
| 215 | Selective colour | Medium | ❌ missing | — | ✅ covered | extras_fx.selective_color |
| 216 | Light leak | Easy | ✅ covered | pixel.lightLeak + backgrounds.lightLeaks | ✅ covered | — |
| 217 | Film grain | Easy | ✅ covered | PostFx.Grain + pixel.filmGrain | ✅ covered | — |
| 218 | Animated hue cycle | Easy | ✅ covered | pixel.hueShift + PostFx.PixelTrack | ✅ covered | — |
| 219 | Bleach bypass | Easy | ❌ missing | — | ✅ covered | extras_fx.bleach_bypass |
| 220 | Exposure flash | Easy | ✅ covered | pixel.exposureFlash + transitions.flash-white | ✅ covered | — |

### I. UI Components

| # | Item | Diff. | Before | Before impl | After | Wave 5 |
|---|---|---|---|---|---|---|
| 221 | Cursor glide | Easy | ✅ covered | uikit.cursor_arrow + motion + motion.bezier | ✅ covered | — |
| 222 | Click ripple | Easy | ✅ covered | uikit.click_ripple / click_ripple_anim | ✅ covered | — |
| 223 | Toast notification | Easy | ✅ covered | uikit.toast + motion | ✅ covered | — |
| 224 | Chat typing dots | Easy | ✅ covered | uikit.typing_indicator / typing_anim | ✅ covered | — |
| 225 | Browser frame | Easy | ✅ covered | uikit.browser_window | ✅ covered | — |
| 226 | Phone mockup scroll | Medium | ◐ partial | uikit.phone_frame (static) | ◐ partial | — |
| 227 | Card slide-in | Easy | ✅ covered | uikit.card + motion.slide_box | ✅ covered | — |
| 228 | Pill morph | Medium | ❌ missing | — | ❌ missing | — |
| 229 | Progress indicator | Easy | ✅ covered | uikit.progress_bar / progress_anim | ✅ covered | — |
| 230 | Button hover/press | Easy | ❌ missing | — | ✅ covered | extras.button_press |
| 231 | Toggle switch | Easy | ◐ partial | uikit.toggle (static) | ◐ partial | — |
| 232 | Slider drag | Easy | ◐ partial | uikit.slider (static) | ◐ partial | — |
| 233 | Search typing | Medium | ❌ missing | — | ✅ covered | extras.search_dropdown |
| 234 | Bottom sheet | Easy | ❌ missing | — | ✅ covered | extras.bottom_sheet |
| 235 | Tooltip | Easy | ✅ covered | uikit.tooltip | ✅ covered | — |
| 236 | Reaction burst | Medium | ❌ missing | — | ✅ covered | extras.reaction_burst |
| 237 | Like heart pop | Easy | ❌ missing | — | ✅ covered | extras.heart_pop |
| 238 | Checklist tick | Easy | ❌ missing | — | ✅ covered | extras.checklist_tick |
| 239 | Keyboard overlay | Medium | ❌ missing | — | ✅ covered | extras.keyboard_overlay |
| 240 | Chat conversation | Medium | ❌ missing | — | ✅ covered | extras.chat_conversation |
| 241 | Metric card | Easy | ✅ covered | uikit.metric_card + dataviz.stat_card | ✅ covered | — |
| 242 | Pricing card | Medium | ✅ covered | uikit.pricing_card | ✅ covered | — |
| 243 | Testimonial card | Medium | ✅ covered | uikit.quote_card + templates.testimonial | ✅ covered | — |
| 244 | CTA pulse | Easy | ❌ missing | — | ✅ covered | extras.cta_pulse |
| 245 | QR reveal | Medium | ❌ missing | — | ✅ covered | extras.qr_reveal |
| 246 | Avatar stack | Easy | ✅ covered | uikit.avatar_stack | ✅ covered | — |
| 247 | Tab bar switch | Easy | ◐ partial | uikit.tabs (static) | ◐ partial | — |
| 248 | Onboarding dots | Easy | ❌ missing | — | ✅ covered | extras.onboarding_dots |
| 249 | Drag-and-drop | Medium | ❌ missing | — | ❌ missing | — |
| 250 | Recording frame | Easy | ❌ missing | — | ✅ covered | extras.recording_frame |
| 251 | Caption bar | Easy | ✅ covered | captions.render styles | ✅ covered | — |
| 252 | Sidebar open | Easy | ◐ partial | uikit.sidebar_shell (static) | ◐ partial | — |

### J. Icons / Logos

| # | Item | Diff. | Before | Before impl | After | Wave 5 |
|---|---|---|---|---|---|---|
| 253 | Logo stroke draw | Easy | ✅ covered | icons.squiggle + trim | ✅ covered | — |
| 254 | Logo mark morph | Medium | ❌ missing | — | ❌ missing | — |
| 255 | Logo build | Medium | ❌ missing | — | ❌ missing | — |
| 256 | Icon swap morph | Medium | ❌ missing | — | ❌ missing | — |
| 257 | Icon bounce | Easy | ❌ missing | — | ❌ missing | — |
| 258 | Icon orbit | Easy | ✅ covered | icons.orbit + uikit.orbit_ring | ✅ covered | — |
| 259 | Icon grid stagger | Easy | ❌ missing | — | ✅ covered | extras.grid_repeater (icon prototypes) |
| 260 | Logo liquid fill | Medium | ◐ partial | extras.liquid_fill (shape, not logo) | ◐ partial | — |
| 261 | Logo shine | Easy | ❌ missing | — | ✅ covered | extras.logo_shine |
| 262 | Logo particle assemble | Hard | ❌ missing | — | ❌ missing | — |
| 263 | Logo coin spin | Medium | ❌ missing | — | ❌ missing | — |
| 264 | Logo glitch | Medium | ◐ partial | pixel.glitch (post) | ◐ partial | — |
| 265 | Logo letter reveal | Easy | ✅ covered | core per-char animators / typeanim | ✅ covered | — |
| 266 | Icon line-to-fill | Easy | ❌ missing | — | ❌ missing | — |
| 267 | Badge pop | Easy | ❌ missing | — | ✅ covered | extras.badge_pop |
| 268 | Brand pattern tile | Medium | ◐ partial | backgrounds patterns (not brand motifs) | ◐ partial | — |
| 269 | Wordmark underline sweep | Easy | ✅ covered | typeanim.underline_reveal | ✅ covered | — |

### K. Audio-Reactive

| # | Item | Diff. | Before | Before impl | After | Wave 5 |
|---|---|---|---|---|---|---|
| 270 | Waveform bars | Easy | ❌ missing | — | ✅ covered | extras.waveform_bars |
| 271 | Circular waveform | Medium | ❌ missing | — | ✅ covered | extras.circular_waveform |
| 272 | Spectrum bars | Medium | ❌ missing | — | ✅ covered | extras.spectrum_bars |
| 273 | Oscilloscope | Medium | ❌ missing | — | ✅ covered | extras.oscilloscope |
| 274 | Kick pulse | Easy | ✅ covered | audio.reactive_band / reactive_onset | ✅ covered | — |
| 275 | Bass glow | Easy | ◐ partial | audio.reactive_band + layer glow | ◐ partial | — |
| 276 | Beat word pop | Easy | ✅ covered | audio.beats + text animators | ✅ covered | — |
| 277 | Beat cut | Easy | ✅ covered | audio.beats + timeline | ✅ covered | — |
| 278 | Beat particle burst | Medium | ❌ missing | — | ✅ covered | extras.beat_particle_burst |
| 279 | Volume meter | Easy | ❌ missing | — | ✅ covered | extras.volume_meter |
| 280 | Spectrogram waterfall | Hard | ❌ missing | — | ❌ missing | — |
| 281 | Audio camera shake | Easy | ✅ covered | audio.reactive_waveform + motion.shake | ✅ covered | — |
| 282 | Beat gradient | Easy | ◐ partial | audio-reactive tracks | ◐ partial | — |
| 283 | Karaoke lyric sync | Medium | ✅ covered | captions.karaoke_captions | ✅ covered | — |
| 284 | Voiceover waveform progress | Easy | ❌ missing | — | ✅ covered | extras.voiceover_waveform_progress |

### L. Data Viz

| # | Item | Diff. | Before | Before impl | After | Wave 5 |
|---|---|---|---|---|---|---|
| 285 | Bar chart grow | Easy | ✅ covered | dataviz.barChart | ✅ covered | — |
| 286 | Bar race | Hard | ❌ missing | — | ❌ missing | — |
| 287 | Line chart draw | Easy | ✅ covered | dataviz.lineChart / areaChart | ✅ covered | — |
| 288 | Donut sweep | Easy | ✅ covered | dataviz.donutChart | ✅ covered | — |
| 289 | Radial gauge | Easy | ✅ covered | dataviz.gauge | ✅ covered | — |
| 290 | KPI count-up | Easy | ✅ covered | dataviz.counter / stat_card | ✅ covered | — |
| 291 | Bubble scatter | Easy | ✅ covered | dataviz.bubbleChart / scatterChart | ✅ covered | — |
| 292 | Heatmap grid | Easy | ✅ covered | dataviz.heatmap | ✅ covered | — |
| 293 | Map highlight | Medium | ❌ missing | (no map dataset) | ❌ missing | — |
| 294 | Network graph | Medium | ❌ missing | — | ✅ covered | extras.network_graph |
| 295 | Sankey flow | Hard | ❌ missing | — | ❌ missing | — |
| 296 | Funnel chart | Easy | ✅ covered | dataviz.funnelChart | ✅ covered | — |
| 297 | Candlestick chart | Medium | ❌ missing | — | ✅ covered | extras.candlestick |
| 298 | Data table rows | Easy | ✅ covered | dataviz.miniTable + uikit.list_rows | ✅ covered | — |
| 299 | Comparison bars | Easy | ✅ covered | dataviz.comparisonBars | ✅ covered | — |
| 300 | Word cloud | Medium | ❌ missing | — | ✅ covered | extras.word_cloud |
| 301 | Milestone timeline | Easy | ✅ covered | dataviz.timeline | ✅ covered | — |
| 302 | Stepper progress | Easy | ✅ covered | dataviz.stepProgress + uikit.stepper | ✅ covered | — |
| 303 | Isometric 3D bars | Hard | ❌ missing | — | ❌ missing | — |
| 304 | Sparkline | Easy | ✅ covered | dataviz.sparkline | ✅ covered | — |

### M. Backgrounds / Textures

| # | Item | Diff. | Before | Before impl | After | Wave 5 |
|---|---|---|---|---|---|---|
| 305 | Aurora gradient | Easy | ✅ covered | backgrounds.aurora / auroraGlass | ✅ covered | — |
| 306 | Film grain | Easy | ✅ covered | backgrounds.grain + PostFx.Grain | ✅ covered | — |
| 307 | Halftone dots | Easy | ✅ covered | backgrounds.halftone + pixel.halftone | ✅ covered | — |
| 308 | Blueprint grid | Easy | ✅ covered | backgrounds.blueprintGrid | ✅ covered | — |
| 309 | Topographic contours | Medium | ✅ covered | backgrounds.topo | ✅ covered | — |
| 310 | Blob backdrop | Medium | ◐ partial | backgrounds.meshGradient (static blobs) | ◐ partial | — |
| 311 | Paper texture | Easy | ✅ covered | backgrounds.paper | ✅ covered | — |
| 312 | Bokeh field | Easy | ✅ covered | backgrounds.bokeh | ✅ covered | — |
| 313 | Starfield drift | Easy | ✅ covered | backgrounds.starfield + motion.starfield | ✅ covered | — |
| 314 | Fluid sim | Hard | ❌ missing | — | ❌ missing | — |
| 315 | Retro grid | Easy | ❌ missing | — | ✅ covered | extras.retro_grid |
| 316 | Plexus web | Medium | ❌ missing | — | ✅ covered | extras.plexus_network |
| 317 | Ripple rings | Easy | ✅ covered | motion.rippleRings | ✅ covered | — |
| 318 | Geometric tiles | Medium | ❌ missing | — | ✅ covered | extras.geometric_tiles |
| 319 | Diagonal stripes | Easy | ✅ covered | backgrounds.diagonalStripes | ✅ covered | — |
| 320 | Checker floor | Easy | ◐ partial | backgrounds.checkerboard (flat) | ◐ partial | — |
| 321 | Caustics | Hard | ❌ missing | — | ❌ missing | — |
| 322 | Iridescent gradient | Easy | ❌ missing | — | ✅ covered | extras.iridescent_gradient |
| 323 | Glass blobs | Medium | ◐ partial | backgrounds.glassPanel / auroraGlass | ◐ partial | — |
| 324 | Light burst | Medium | ❌ missing | — | ✅ covered | extras.god_rays |
| 325 | Paper cut layers | Medium | ❌ missing | — | ❌ missing | — |
| 326 | Matrix code rain | Medium | ❌ missing | — | ✅ covered | extras.matrix_rain |
| 327 | Wave mesh | Medium | ❌ missing | — | ✅ covered | extras.wave_mesh |
| 328 | Comic halftone burst | Easy | ❌ missing | — | ✅ covered | extras.comic_halftone_burst |
| 329 | Scrolling wallpaper | Easy | ◐ partial | backgrounds loopable patterns | ◐ partial | — |
| 330 | Noise dissolve backdrop | Easy | ❌ missing | — | ✅ covered | extras.noise_dissolve_backdrop |

## 2. BLMO-2 reference primitives (98)

✅ 67 · ◐ 28 · ❌ 3. Most map directly to existing Wave-1/2 packages or compositions of them.

| # | Primitive | Status | Implementation |
|---|---|---|---|
| 1 | `title-slow-scale-up` | ◐ partial | templates + motion pushIn/overshoot |
| 2 | `word-append-fade` | ✅ covered | core anim_words_rise |
| 3 | `title-split-slide` | ◐ partial | compose two text layers with slide/scale tracks |
| 4 | `title-blue-gradient-wipe` | ✅ covered | typeanim.gradient_wipe |
| 5 | `text-selection-frame` | ◐ partial | uikit.selection_ring |
| 6 | `word-append-type` | ✅ covered | typeanim.typewriter_caret / tracking |
| 7 | `font-swap-flicker` | ✅ covered | typeanim.font_swap |
| 8 | `caret-blink` | ✅ covered | uikit.caret_anim + typeanim.typewriter_caret |
| 9 | `text-color-wipe-fill` | ✅ covered | typeanim.gradient_wipe |
| 10 | `typewriter-char-reveal` | ✅ covered | typeanim.typewriter_caret |
| 11 | `text-shrink-zoom` | ◐ partial | scale/position tracks on text |
| 12 | `char-by-char-type-fast` | ✅ covered | typeanim.typewriter_caret |
| 13 | `word-sequence-type-on` | ✅ covered | core anim_words_rise |
| 14 | `kinetic-type-slide-in-from-left` | ✅ covered | core enter_slide_x + typeanim |
| 15 | `giant-word-overlay` | ✅ covered | extras.title_stack / templates |
| 16 | `text-collapse-to-top-left` | ❌ missing | shared-element text morph needs path morphing |
| 17 | `inline-icon-pill` | ◐ partial | uikit.chip + icons |
| 18 | `text-reflow-around-gap` | ❌ missing | needs text layout with inline gaps |
| 19 | `word-by-word-underline-reveal` | ✅ covered | typeanim.underline_reveal |
| 20 | `text-to-searchbar-morph` | ◐ partial | uikit.search_bar (no text morph) |
| 21 | `small-caption-line` | ✅ covered | captions.lower_third / caption styles |
| 22 | `script-wordmark` | ◐ partial | icons.squiggle (script face not bundled) |
| 23 | `handwritten-meta-caption` | ◐ partial | uikit.chip_row + icons |
| 24 | `ui-card-waterfall` | ❌ missing | not added |
| 25 | `card-toss-rotation` | ◐ partial | uikit.tilted_card |
| 26 | `staggered-card-scatter` | ◐ partial | uikit.motion.cascade_slide |
| 27 | `ui-card-stagger-pop-in` | ✅ covered | uikit.motion.cascade_pop |
| 28 | `glass-card-slide-in` | ✅ covered | uikit.glass_card + motion.slide_layer |
| 29 | `card-bottom-blue-gradient` | ◐ partial | uikit.cards gradient surface |
| 30 | `dark-instruction-card-slide` | ✅ covered | uikit.card dark variant |
| 31 | `selection-fragment-pop-in` | ◐ partial | uikit.selection_ring |
| 32 | `tinted-glass-chip` | ✅ covered | uikit.glass_card / chip |
| 33 | `selection-box-with-handles` | ✅ covered | uikit.selection_ring |
| 34 | `handle-drag-scale` | ◐ partial | uikit.selection_ring + motion |
| 35 | `mouse-pointer-approach` | ✅ covered | uikit.cursor_arrow + motion.bezier.path_follow |
| 36 | `cursor-bounding-box` | ◐ partial | uikit.selection_ring |
| 37 | `cursor-click-ripple` | ✅ covered | uikit.click_ripple_anim |
| 38 | `cursor-slide-in` | ✅ covered | uikit.motion.slide_layer + cursor_arrow |
| 39 | `mitt-cursor-glide` | ✅ covered | uikit.cursor_arrow glove + path follow |
| 40 | `cursor-drag-grab` | ◐ partial | cursor_arrow + slider (static) |
| 41 | `cursor-glide` | ✅ covered | motion.bezier.path_follow + cursor_arrow |
| 42 | `card-select-fill` | ✅ covered | uikit.card selected state |
| 43 | `pill-hover-highlight` | ✅ covered | uikit.chip active |
| 44 | `slider-track-fill` | ✅ covered | uikit.slider |
| 45 | `slider-knob-drag` | ◐ partial | uikit.slider (static) + motion |
| 46 | `number-count-up` | ✅ covered | dataviz.counter / typeanim.count_up |
| 47 | `searchbar-send-button` | ✅ covered | uikit.search_bar |
| 48 | `text-shimmer-typing` | ✅ covered | typeanim.shimmer_text |
| 49 | `chat-pill-pop-in` | ✅ covered | uikit.chat_bubble + motion.pop |
| 50 | `done-pill-pop` | ✅ covered | uikit.badge / feedback |
| 51 | `inline-tag-pill` | ✅ covered | uikit.chip |
| 52 | `mascot-circular-portrait` | ✅ covered | icons.mascot |
| 53 | `blue-halo-glow` | ✅ covered | motion.radial_glow + backgrounds.bokeh |
| 54 | `curved-wire-draw-on` | ◐ partial | transitions.line_draw_reveal |
| 55 | `icon-stack-pop` | ✅ covered | uikit.app_icon_row + cascade_pop |
| 56 | `icon-fan-burst` | ◐ partial | motion.shapes_burst + icons |
| 57 | `icon-spring-pop-stagger` | ✅ covered | uikit.motion.cascade_pop |
| 58 | `icon-cluster-idle-bob` | ✅ covered | uikit.motion.float_layer |
| 59 | `orbit-icon-ring` | ✅ covered | uikit.orbit_ring / orbit_spin + icons.orbit |
| 60 | `icon-token-swarm-in` | ◐ partial | icons.orbit pop-in (linear paths only) |
| 61 | `token-float-bob` | ✅ covered | motion.float_bob / uikit.float_layer |
| 62 | `photo-swap-crossfade` | ◐ partial | media layers + opacity tracks |
| 63 | `ring-reorganize-spring` | ◐ partial | uikit.orbit_ring (static radii) |
| 64 | `sticker-pop-in-spring` | ✅ covered | extras.sticker_pop + uikit.motion.pop_box |
| 65 | `sticker-idle-tilt` | ✅ covered | motion.wobble / pendulum |
| 66 | `glyph-orbit-halo` | ◐ partial | icons.orbit with text glyph prototypes |
| 67 | `glyph-pop-in-stagger` | ✅ covered | icons.orbit stagger + core text animators |
| 68 | `random-tumble-rotation` | ◐ partial | motion.jiggle / pendulum |
| 69 | `logo-spring-pop-in` | ✅ covered | icons.squiggle + spring tracks |
| 70 | `logo-glow-pulse` | ✅ covered | layer.glow + pulse tracks |
| 71 | `mockup-layer-parallax` | ✅ covered | motion.parallax |
| 72 | `tile-slide-in-from-left` | ✅ covered | uikit.motion.slide_box |
| 73 | `hard-cut` | ✅ covered | transitions.hard-cut |
| 74 | `zoom-blur-transition` | ✅ covered | transitions.zoom-blur-out |
| 75 | `collapse-to-dot-transition` | ✅ covered | transitions.collapse-to-dot |
| 76 | `blur-white-dissolve` | ✅ covered | transitions.blur-white-dissolve |
| 77 | `white-bloom-transition` | ✅ covered | transitions.white-bloom |
| 78 | `global-fade-to-black` | ✅ covered | timeline.dip (fade to black) |
| 79 | `camera-zoom-out-settle` | ◐ partial | motion.pushIn / overshootSettle |
| 80 | `slow-push-in` | ✅ covered | motion.pushIn |
| 81 | `breathing-zoom` | ✅ covered | motion.breathingPulse / pushIn |
| 82 | `split-screen-panel` | ◐ partial | layer rects + backgrounds |
| 83 | `mirror-vertical-transition` | ◐ partial | transitions slide/push presets |
| 84 | `photo-swap-crossfade` | ◐ partial | duplicate of 62 |
| 85 | `field-lavender-gradient` | ✅ covered | backgrounds.palettes.LAVENDER + dotMatrix |
| 86 | `dot-matrix-texture-drift` | ✅ covered | backgrounds.dotMatrix + pixel.dotMatrix |
| 87 | `grain-loop` | ✅ covered | backgrounds.grain + PostFx.Grain |
| 88 | `radial-blue-glow` | ✅ covered | motion.radialGlow + bokeh |
| 89 | `soft-card-drop-shadow` | ✅ covered | uikit.theme.shadow_soft |
| 90 | `gaussian-blur-backdrop` | ✅ covered | pixel.frostedGlass / gaussianBlur |
| 91 | `wireframe-grid-overlay` | ✅ covered | backgrounds.blueprintGrid |
| 92 | `film-vignette-grade` | ✅ covered | media.Grade + PostFx.Vignette |
| 93 | `sparkle-bokeh-particles` | ✅ covered | motion.sparkle + backgrounds.bokeh |
| 94 | `blur-zoom-wipe-out` | ✅ covered | transitions.zoom-blur-out / blur-white |
| 95 | `live-action-pill-tag-pop` | ✅ covered | uikit.chip + motion |
| 96 | `type-on-word-sequence` | ✅ covered | core anim_words_rise |
| 97 | `blur-bloom-fade-in` | ✅ covered | transitions.white-bloom / blur-white |
| 98 | `mockup-card-fly-in-zoom` | ◐ partial | uikit.motion.slide_box + motion.zoom |

## 3. BLMO-2 asset catalog (85)

✅ 63 · ◐ 22 · ❌ 0. The catalogue mixes reusable components (covered by icons/uikit/backgrounds/sound) with reference-ad-specific imagery and footage (kept external; `effects.media` loads them when supplied).

| # | Asset | Status | Implementation / note |
|---|---|---|---|
| 1 | Muse mascot — plush hero | ✅ covered | icons.mascot.mascot_animated |
| 2 | Muse mascot — sticker variant | ◐ partial | icons.mascot (no die-cut sticker finish) |
| 3 | Muse script wordmark | ◐ partial | icons.squiggle (no script face bundled) |
| 4 | Muse M squiggle logo | ✅ covered | icons.squiggle.logo_m_gradient |
| 5 | Small white M-logo app token | ✅ covered | icons.squiggle.logo_badge / marks |
| 6 | Gradient blue icon tile | ✅ covered | icons.marks tiles |
| 7 | Micro pill label | ◐ partial | uikit.chip / badge |
| 8 | Muse agent 1/2/3 labels | ◐ partial | uikit.badge / chip variants |
| 9 | Facebook f app tile | ◐ partial | icons.marks meta tile |
| 10 | Asana | ✅ covered | icons.marks asana |
| 11 | Slack | ✅ covered | icons.marks hash |
| 12 | Dropbox | ✅ covered | icons.marks dropbox |
| 13 | Google Drive | ✅ covered | icons.marks drive |
| 14 | Google Docs | ✅ covered | icons.marks docs |
| 15 | Google Sheets | ✅ covered | icons.marks sheets |
| 16 | Google Slides | ✅ covered | icons.marks slides |
| 17 | Gmail | ✅ covered | icons.marks gmail |
| 18 | ChatGPT / OpenAI | ✅ covered | icons.marks ai |
| 19 | Notion | ✅ covered | icons.marks notion |
| 20 | Google Keep | ✅ covered | icons.marks keep |
| 21 | Google Calendar / tile | ✅ covered | icons.marks calendar |
| 22 | Shopping cart icon | ✅ covered | icons.icons cart |
| 23 | GitHub / code icon | ✅ covered | icons.marks github / icons.icons code |
| 24 | Generic heart/drive/doc tokens | ◐ partial | icons.marks + icons.icons (generic set) |
| 25 | Blue chat/phone glyph | ✅ covered | icons.icons chat |
| 26 | Blue arrow-right button | ✅ covered | uikit.icon_button |
| 27 | Blue send/up-arrow button | ✅ covered | uikit.search_bar |
| 28 | Paper-plane blue token | ◐ partial | icons.icons send |
| 29 | Lavender field background | ✅ covered | backgrounds.palettes.LAVENDER + dotMatrix |
| 30 | Split-screen frame | ◐ partial | layer rects + backgrounds |
| 31 | Dot-matrix texture tile | ✅ covered | backgrounds.dotMatrix |
| 32 | Selection text frame | ✅ covered | uikit.selection_ring |
| 33 | Selection box with handles | ✅ covered | uikit.selection_ring |
| 34 | Chat bubble pills | ✅ covered | uikit.chat_bubble |
| 35 | Connections card | ✅ covered | uikit.connections_card |
| 36 | Dark instruction card | ✅ covered | uikit.card (dark) |
| 37 | Wire connector lines | ◐ partial | transitions.line_draw_reveal |
| 38 | Text label icon pair | ✅ covered | uikit.chip_row + icons |
| 39 | Schedule time cards | ✅ covered | uikit.schedule_slots |
| 40 | Schedule headline + ellipsis | ✅ covered | uikit.schedule_slots |
| 41 | Budget slider component | ✅ covered | uikit.slider |
| 42 | Category pills | ✅ covered | uikit.chip / chip_row |
| 43 | Slider headline | ◐ partial | uikit.text + icon_button |
| 44 | Search pill | ✅ covered | uikit.search_bar |
| 45 | Browser/inbox mockup cards | ✅ covered | uikit.browser_window |
| 46 | Muse agent foreground card | ◐ partial | uikit.browser_window / card |
| 47 | Illustrated cursor | ✅ covered | uikit.cursor_arrow |
| 48 | White-glove / mitt cursor | ✅ covered | uikit.cursor_arrow style glove |
| 49 | OS arrow cursor | ✅ covered | uikit.cursor_arrow style os |
| 50 | Blue caret bar | ✅ covered | uikit.text_caret / caret_anim |
| 51 | Resize/drag round handle | ◐ partial | uikit.selection_ring |
| 52 | Divider dots | ✅ covered | uikit.icons dot |
| 53 | Segmented progress bars | ✅ covered | uikit.segmented_control / progress |
| 54 | Drag handle | ◐ partial | uikit.selection_ring |
| 55 | Reset/retry pill | ✅ covered | uikit.icon_button |
| 56 | Display Sans — Giant | ✅ covered | typeanim / templates typography |
| 57 | Display Sans — Headline | ✅ covered | templates / typeanim typography |
| 58 | Headline — Medium | ✅ covered | templates / typeanim typography |
| 59 | Body / UI medium | ✅ covered | uikit text helpers |
| 60 | Micro label | ✅ covered | uikit text helpers |
| 61 | Muted title | ✅ covered | uikit text + theme MUTED |
| 62 | Serif italic accent | ◐ partial | typeanim.font_swap (serif face not bundled) |
| 63 | Script wordmark | ◐ partial | icons.squiggle |
| 64 | Number display | ✅ covered | typeanim.count_up / dataviz counters |
| 65 | Mono/decorative glyph set | ◐ partial | icons.icons subset |
| 66 | Film grain tile | ✅ covered | backgrounds.grain + pixel.filmGrain |
| 67 | Soft blue radial glow | ✅ covered | motion.radialGlow + backgrounds.bokeh |
| 68 | Sparkle/star particle atlas | ✅ covered | motion.sparkle |
| 69 | Wireframe grid overlay | ✅ covered | backgrounds.blueprintGrid |
| 70 | Blurred web/code backdrop | ✅ covered | pixel.frostedGlass |
| 71 | Blue gradient wash end card | ✅ covered | backgrounds palettes + meshGradient |
| 72 | Soft drop-shadow preset (blue) | ✅ covered | uikit.theme.shadow_soft |
| 73 | Soft card shadow (neutral) | ✅ covered | uikit.theme.shadow_card |
| 74 | Plate 1 — Train commuter | ◐ partial | media loader present; footage not shipped |
| 75 | Plate 2 — Woman at desk | ◐ partial | media loader present; footage not shipped |
| 76 | Plate 3 — Man reading at home | ◐ partial | media loader present; footage not shipped |
| 77 | Plate 4 — Man reading by window | ◐ partial | media loader present; footage not shipped |
| 78 | Plate 5 — Orbit hub hero photos | ◐ partial | media loader present; photos not shipped |
| 79 | Mini photo avatars | ◐ partial | uikit.avatar (initial avatars, no photos) |
| 80 | Pill tag icons | ✅ covered | icons.icons send / bag / globe |
| 81 | Music bed ~123 BPM | ✅ covered | sound.music.drum_loop / mini_track |
| 82 | SFX accent set | ✅ covered | sound.registry (40 cues) |
| 83 | Final chime/tail | ✅ covered | sound.cues.sparkle_chime / bell / ding |
| 84 | Contact sheets | ✅ covered | gallery examples (motion/pixel/extras sheets) |
| 85 | Machine-readable timeline | ✅ covered | sound.beatgrid.from_timeline_json |

## 4. Aliases (not re-implemented)

Catalogue entries sharing a mechanism with an existing package are aliases, not duplicates:

| Catalogue item | Existing implementation |
|---|---|
| Typewriter / terminal typing (#1, #42) | `typeanim.typewriter_caret`, `typeanim.terminal` |
| Lower third / marquee ticker (#32–33) | `captions.lower_third`, `captions.ticker_tape` |
| Number counter / stat count-up / odometer (#29–31) | `typeanim.count_up`, `dataviz.counters.odometer` |
| Glitch text / logo glitch (#24, #264) | `pixel.glitch` post effect |
| Chrome bevel (#27) | `pixel.bevel` + `typeanim.gradient_text` |
| Radial line burst (#54) | `motion.streaks`, `motion.click_burst` |
| Progress ring / bar (#60–61) | `dataviz.radial_progress`, `uikit.progress_bar` |
| Squash & stretch / jelly wobble (#67, #72) | `motion.squash_stretch`, `motion.wobble` |
| Dolly / pan / tilt / dutch / shake / handheld (#130–135) | `effects.motion` camera ops |
| Dust / confetti / sparkle / snow / rain / bubbles / fireflies / orbit / ripple (#152–175) | `effects.motion` particle presets |
| RGB split / slice / block / scanlines / ripple / displace / pixelate (#179–199) | `effects.pixel` ops |
| Duotone, curves, levels, hueShift, vignette, bloom, light leak, grain, flash (#207–220) | `effects.pixel` + core `PostFx` |
| Cursor, click ripple, toast, typing dots, frames, cards, inputs, pricing, testimonial (#221–252) | `effects.uikit` |
| Audio bars / beat pulse / voiceover wave (#270–284) | `effects.sound` + `blood_motion.audio` reactive tracks |
| Bar/line/donut/gauge/KPI/scatter/heatmap/funnel/timeline/sparkline (#285–304) | `effects.dataviz` |
| Aurora, grain, halftone, blueprint, topo, paper, bokeh, starfield, stripes (#305–330) | `effects.backgrounds` |
| Icon orbit, logo draw, letter reveal, underline sweep (#253–269) | `effects.icons`, `typeanim` |
| Iris/clock/diagonal/curtain/glitch/luma/pixel/parallax/gradient transitions (#92–127) | `effects.transitions` |

## 5. What remains missing, and why

- **Hard items (37) that need solvers, path morphing or true 3D**: text morph (#15), liquid text (#25), gravity text (#36), text match-cut (#43), shape morph (#48), boolean morph (#63), shape shatter (#66), ink bleed (#84), liquid reveal (#88), cube rotate (#102), 3D cube (#141), mesh warp (#145), 3D ribbon (#146), fire (#155), liquid splash (#160), logo particle assembly (#167), sand dissolve (#172), particle reassemble (#178), datamosh (#182), pixel sorting (#188), slit-scan (#196), watercolour edge (#204), spectrogram waterfall (#280), bar race (#286), Sankey (#295), isometric 3D bars (#303), fluid sim (#314), caustics (#321). The Wave-1 CPU renderer has no solver/path-morph/3D primitives (roadmap Wave 3).
- **Engine limits**: variable-font animation (#16 — TrueType `glyf` only), 3D layer/card flips and cube (#14, #100–101, #119, #139–140 — uniform scale + 2D rotation only), map highlight (#293 — no map dataset).
- **Easy/Medium backlog not reached in this pass**: letterbox close (#123), tilt-shift (#148), floor reflection (#150), paper tear/brush reveals (#82–83), letterbox/camera-shutter/grid-flip/paint-swipe/spin transitions (#100, #110, #115, #125–126), pill morph (#228), drag-and-drop (#249), icon bounce/line-to-fill (#257, #266), logo mark morph/build/coin spin (#254–255, #263), paper cut layers (#325), plus Medium BLMO-2 gaps (text-collapse, text reflow, card waterfall, icon fan/swarm, drag-grab). All are feasible with the same layer/`Cam` API.
- **Host assets**: live-action plates and imported brand logos/fonts are reference-specific media; `effects.media` loads them when supplied but they are not committed.