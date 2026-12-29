# Studio preview server

Blood Motion ships a local, browser-based preview so you can scrub a composition frame by frame
without rendering the whole video. The server runs from the CLI package (`cli/preview.blood`,
`cli/preview_html.blood`) and serves a single-page app from `http://127.0.0.1:<port>/`.

```sh
export PATH="$HOME/.blood/bin:$PATH"
blood run examples.promo.main -- preview --port 4321 --name "Promo"
# preview: 1280x720 @ 60 fps, 6.85s (411 frames), 27 thumbnails, audio=true (451 ms)
# preview: http://127.0.0.1:4321/  (Ctrl+C or POST /api/shutdown to stop)
```

The preview is local-only: the socket binds `127.0.0.1` and is never exposed publicly. Open the
URL in any browser on the same machine.

## Flags

| Flag | Default | Meaning |
|---|---|---|
| `--port <n>` | `4321` | TCP port on `127.0.0.1` |
| `--name <label>` | `Blood Motion scene` | Scene name shown in the header |
| `--at <seconds>` | `0` | Initial playhead position (also works as the resume time after a reload) |
| `--thumb-width <px>` | `320` | Width of the pre-rendered storyboard thumbnails (height keeps the aspect ratio) |
| `--no-thumbs` | off | Skip thumbnail pre-rendering (startup is instant, scrubbing has no stretch preview) |
| `--render-out <path>` | `preview-render.mp4` | Output path used by the "Render MP4" button |
| `--entry <module>` | empty | Module to invoke for the render button instead of the current executable (`/proc/self/exe`). Useful on systems without `/proc`, e.g. `--entry examples.promo.main` |

`--size WxH`, `--fps`, and the other standard render flags still apply to the preview's scene, so
`blood run examples.promo.main -- preview --fps 30 --size 960x540` previews the overridden output.

## What the page shows

- **Header** — scene name, resolution, fps, duration, frame count, and an `audio` chip when the
  timeline has a soundtrack.
- **Frame canvas** — the current full-resolution frame, rendered server-side through the
  frame-pure `blood_motion.timeline.render_frame` path and encoded to PNG.
- **Transport** — play/pause, previous/next frame, time readout, frame counter, and an audio track
  strip with a playhead and waveform peaks when the scene has audio. During playback the audio
  element drives the clock when available; the thumbnails are stepped at the scene fps.
- **Scrubber** — a range input over the timeline. While dragging, the nearest pre-rendered
  thumbnail is shown immediately; when the drag settles, the full-resolution frame is requested
  (`/api/frame?f=<index>`). Keyboard: Space plays/pauses, `←`/`→` steps one frame,
  `Shift+←`/`Shift+→` steps ten frames.
- **Storyboard** — a grid of labelled contact thumbnails (4 per second, capped at 64) pre-rendered
  at `--thumb-width`; click any thumbnail to seek there.
- **Export** — the "Render MP4" button POSTs `/api/render`, which shells out to the CLI render
  path (`render --out <render-out>`) in the current working directory. When it finishes, a
  download link to `/api/render.mp4` appears. Audio is muxed by the CLI as usual.

## HTTP endpoints

| Route | Method | Response |
|---|---|---|
| `/` | GET | The single-page preview UI (`text/html`) |
| `/api/meta` | GET | Scene metadata: name, width, height, fps, duration, frames, thumbnail frames, audio flag, waveform peaks, render path, start frame |
| `/api/frame?f=<n>` or `/api/frame?t=<s>` | GET | Full-resolution PNG of that frame (`image/png`); out-of-range is 404 |
| `/api/thumb?i=<n>` | GET | Pre-rendered storyboard thumbnail PNG |
| `/api/audio` | GET | The timeline soundtrack as WAV (`audio/wav`), 404 when silent |
| `/api/render` | POST | Runs the CLI render synchronously and returns `{ok, path, message}` JSON |
| `/api/render.mp4` | GET | The rendered MP4, 404 before a render |
| `/api/health` | GET | `ok` (liveness probe) |
| `/api/shutdown` | POST | Replies `stopping` and exits the accept loop cleanly |

Every response sends `Connection: close` and `Content-Length`; connections are closed via a
`defer` on every exit path. Malformed requests get 400, unknown routes 404, and errors on a single
client connection never stop the server.

## How it is built

- `cli/preview.blood` — server state, thumbnail pre-rendering, PNG frame encoding, WAV peak
  analysis, JSON metadata, HTTP parsing/response building, routing, and the accept loop.
- `cli/preview_html.blood` — the self-contained single-page HTML/CSS/JS app (no external assets,
  no CDN).
- `cli/preview_tests.blood` — unit tests for metadata/Png/peaks/parsing and an end-to-end
  socket test that serves `/`, `/api/meta`, `/api/frame`, `/api/thumb` over localhost and then
  shuts the server down through `/api/shutdown`.

Frames are rendered on demand from the same deterministic engine the CLI uses, so a preview frame
is byte-identical to a still or video frame for the same index. Thumbnails are rendered once at
startup with the timeline re-framed to the thumbnail size (parallelised through `PoolTasks`).
Audio waveform peaks are computed from the WAV header/data chunk on startup (16-bit PCM, mono or
stereo) and embedded in `/api/meta`.

The preview server needs `.Net` in the CLI package caps (and in an example's `caps`/CLI dep caps);
all workspace examples already grant it.

## Graceful shutdown

- `POST /api/shutdown` makes the loop finish the current response, close the listener (through a
  `defer`), and print `preview: stopped`.
- `Ctrl+C` terminates the process; the listening socket is closed by the OS.
- The server handles one request at a time on the accept loop, so a long render blocks other
  preview requests until ffmpeg finishes.

## Reloading after scene edits

The preview serves the scene that was compiled when the server started; it does **not** hot-reload
source files. After editing the scene (or its params: layers, size, fps, duration, audio), stop the
server and run the command again. Changes in size/fps/duration/frame count/audio are picked up
automatically by the next run:

```sh
# edit the scene, then restart and resume at the same time
blood run examples.promo.main -- preview --port 4321 --at 3.4
```

`--at` sets the initial playhead and `start_frame` in `/api/meta`, so you land where you left off.
If the scene's duration changed, the old frame index is clamped to the new range. If the port is
already busy, pick another `--port`; the listener fails with an `IoError` rather than hanging.

## Limits

- Single-threaded request loop; one connection at a time. Full-resolution frames are rendered
  synchronously per request, so rapid scrubbing can queue behind the previous frame.
- Only the most recent full-resolution frame is cached in the server; browsers may cache older
  frames via the `Cache-Control` header.
- Thumbnails: 4 samples per second, capped at 64 frames for long timelines; pre-rendering runs at
  startup (a few hundred ms for a 7 s 720p timeline). Use `--no-thumbs` to skip it.
- Playback performance depends on the pre-rendered thumbnail density and the browser; the
  full-resolution frame is requested when playback pauses.
- Audio playback requires a user gesture (browser autoplay policy), so pressing Play is what
  starts the audio element.
- The "Render MP4" button invokes the current executable through `/proc/self/exe` on Linux. On
  systems without `/proc`, pass `--entry <package>.main` (the `blood` binary must be on `PATH`).
- Render output is written in the server's current working directory; run from the repository root
  so relative asset paths resolve the same way as the CLI.
- Bound to loopback only; there is no authentication because there is no remote access.

## Testing

```sh
blood check
blood test cli/
blood test -k "preview"
```

The socket test in `cli/preview_tests.blood` starts a real listener on an ephemeral port, sends raw
HTTP requests over a loopback client socket, checks the HTML/meta/PNG responses (including PNG
signature and IHDR dimensions and `Content-Length`), and asserts that `POST /api/shutdown` causes
the handler to report a stop.
