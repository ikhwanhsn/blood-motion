# effects.media — image & video layer loading

Host-side helpers for Blood Motion's media layers. The pure engine (`blood_motion.media`,
`blood_motion.layer.image`, `blood_motion.layer.video`) holds the rasters and does all compositing;
this package reads files and shells out to ffmpeg where the engine cannot (`caps: [.Fs, .Process,
.Stdio, .Env]`).

## Quick start

```blood
// still image (PNG or JPEG) decoded via pkg/image
let still = effects.media.image.load("assets/media/still.jpg")     // blood_motion.media.Raster
let img   = effects.media.image.layer("assets/media/still.jpg")    // natural size
img.move_to(640.0, 360.0)
img.size(520.0, 320.0).fit(.Cover).corner(28.0)
img.grade(blood_motion.media.Grade.warm())
img.add_fx(blood_motion.layer.shadow(0.0, 20.0, 40.0, 0.35))
sc.add(img)

// video clip: ffmpeg decodes into a deterministic per-frame cache, then a pure Clip
let cache = blood_motion_cli.app.media_cache_dir(args)   // --media-cache / $BLOOD_MEDIA_CACHE / /tmp
let opts  = effects.media.video.VideoOptions { w: 640u64, h: 360u64, fps: 30u64, looping: true }
let clip  = effects.media.video.decode("assets/media/clip.mp4", cache, opts)
let vid   = blood_motion.layer.video(clip)
vid.move_to(320.0, 540.0).size(460.0, 260.0).corner(26.0).start_at(0.5)
sc.add(vid)
```

## API

| Function | Notes |
|---|---|
| `effects.media.image.load(path)` | decode a PNG/JPEG into a `Raster` (empty raster on failure) |
| `effects.media.image.layer(path)` | image layer at natural size |
| `effects.media.image.layer_fit(path, w, h, fit)` | image layer in a `w x h` box, `.Cover` / `.Contain` / `.Fill` |
| `effects.media.video.VideoOptions` | `{ w, h, fps, speed, trim_start, trim_end, offset, looping }` |
| `effects.media.video.decode(path, cache_dir, opts)` | decode → cached raw frames → `blood_motion.media.Clip` |
| `effects.media.video.layer(path, cache_dir, opts)` | convenience `layer.video(decode(...))` |
| `effects.media.stills.save_png(path, raster)` | encode + write PNG |
| `effects.media.stills.save_jpeg(path, raster, quality)` | encode + write JPEG |
| `effects.media.stills.thumbnail_file(in, out, w, h)` | cover-fit thumbnail as PNG |
| `effects.media.stills.crop_file(in, out, x, y, w, h)` | crop as PNG |
| `effects.media.stills.cover_file(in, out, w, h, quality)` | cover-fit as JPEG |

Pure still helpers (no host access) live in `blood_motion.media`: `decode`, `encode_png`,
`encode_jpeg`, `thumbnail`, `cover_fit`, `contain_fit`, `scaled`, `crop`, `scrim`,
`apply_grade`, `grade_px`, plus the `Grade` presets.

## Video frame cache

`decode` runs one ffmpeg pass:

```
ffmpeg -i <src> -vf "fps=<fps>,scale=<w>:<h>:flags=bilinear" \
       -f image2 -c:v rawvideo -pix_fmt rgba -start_number 0 <dir>/frame_%06d.rgba
```

`<dir>` is `<cache_dir>/clip_<hash>/`, where the hash is FNV-1a over
`"<path>|<w>x<h>@<fps>"`. Each file is named by its frame index (`frame_000000.rgba`, ...) and is
exactly `w * h * 4` bytes; `count.txt` records the frame count. Re-runs reuse the folder, so
renders are repeatable and cheap. `trim_start`, `trim_end`, `offset`, `speed` and `looping` are
applied later by pure frame selection (`blood_motion.media.clip_frame`), so changing them does
not invalidate the cache.

## Tests + demo

`blood test -k media` covers PNG/JPEG decode, fit/crop/scrim/grade, clip timing, cache decode of a
generated MP4 and frame-accurate video layer rendering. The end-to-end demo lives in
`examples/mediademo` (still + card + pip video + full-bleed video cutaway).
