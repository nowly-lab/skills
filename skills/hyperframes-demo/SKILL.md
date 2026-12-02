---
name: hyperframes-demo
description: "Edit a recorded demo take into a short video with HyperFrames (Apache-2.0, rendered locally), using scripts and the command line only, with no MCP server: cut the dead time, speed up waits, zoom on each click with a drawn cursor, add callouts, captions and blurs, and export an MP4 for a pull request. Use when a demo video must be edited but OpenScreen's MCP tools are unavailable or not allowed, or when asked to edit a demo with HyperFrames or without an MCP."
---

# Edit a demo take with HyperFrames

You turn one recorded take into the same kind of video [openscreen-demo](../openscreen-demo/SKILL.md) makes: trim, speed-up, zoom on clicks, cursor, callouts, captions and export. Every step is a script or a CLI command, so this works where MCP servers are restricted. The edit is data (`props.json`). `build_project.py` turns it into a HyperFrames project (HTML), and the HyperFrames CLI renders that project frame by frame on this machine, so the same props always give the same video.

Recording is not part of this skill. Take the take from openscreen-demo's `scripts/demo_take.py` (an iOS take needs no OpenScreen), or use any video you already have.

In commands, `<skill>` is this skill's folder and `<out>` is the take's folder. Keep the rendered video and its project in a folder that lasts, not in a repository.

## 1. Set up

Once per machine:

- Node.js 22 or later, `ffmpeg`/`ffprobe` and Python 3.
- The scripts run the CLI pinned to one release (`npx hyperframes@0.10.8`), with telemetry and the update check off. The first run downloads the CLI and its headless Chrome.

HyperFrames is Apache-2.0 and a local render needs no account; only its cloud rendering is a paid plan, and this skill does not use it. The project uses no animation library (no GSAP), and nothing is fetched while it renders.

## 2. Plan the edit

```bash
python3 <skill>/scripts/plan_edit.py <out>/take.json <out>/take.mp4 <out>/props.json [options]
```

- **iOS take** (`demo_take.py ios`): no options are needed. The taps are already fractions of the video, and `take.json` has `recordingStartedAt`.
- **Web take**: the take is a browser window, so pass what `demo_take.py pointer` prints for it:
  - `--pointer <file with its events>`: `{"events": [...]}` or the bare list.
  - `--crop <x,y,width,height>`: from its `cropRegion`.
  - `--started <recordingStartedAt in epoch ms>`.
- **A video with no `take.json`**: write one with these fields:
  - `"recordingStartedAt": 0`.
  - The clicks as `taps`: `{"at": <ms>, "x": <fraction>, "y": <fraction>}`.
  - The callouts as `callouts`: `{"at": <ms>, "text": "<text>"}`.
- `--captions <file>`: a narrated take's captions, as `[{"startSec", "endSec", "text"}]` in video seconds.
- `--size 720`: the long side of the picture. The output adds a 4% frame around it. At 720, a 30 s pull request video is around 1 MB; use 1080 for a launch clip.

It prints the output length and the counts. It decides each effect from the take's own log:

| Effect | Rule |
|---|---|
| Trim | Cut up to 1 s before the first click or callout, and 2.5 s after the last one. |
| Speed | A pause over 5 s between actions plays at 4×. It keeps 2 s at normal speed on each side, so a zoom eases out before the speed-up. |
| Zoom | Clicks within 3 s and a quarter of the frame of each other share one zoom (1.6×), from 1 s before the first click to 1.5 s after the last. The first 0.5 s stays wide, and consecutive zooms pan from one to the next. |
| Cursor | A cursor moves to each click over 0.6 s and ripples on it. |
| Callouts | One per Maestro `label:`, shown until the next one starts, so two never show at once. A callout followed by the next within 0.3 s is dropped. Callouts sit near the bottom, or near the top on iOS once text input begins (the keyboard is up). |

Every time in `props.json` is in the take's own seconds, so you can edit it by hand when a rule is wrong:

- Move or remove a zoom: `cx` and `cy` are fractions of the cropped picture, and `scale` is its magnification.
- Retime a callout.
- Blur anything private: `"blurs": [{"startSec", "endSec", "x", "y", "width", "height"}]`, in fractions of the cropped picture, so the blur stays on what it hides while a zoom moves the picture.

## 3. Render and check

```bash
bash <skill>/scripts/render_demo.sh <out>/props.json <out>/take.mp4 <video>.mp4 --project <out>/project --stills <out>/stills
```

The script does four things:

1. Writes the project, with the take re-encoded to a constant 30 fps in its `assets/`.
2. Runs `hyperframes check` and stops on any error, printing it. These warnings are expected: `film_silent` (the take is muted), `font_face_local_only` (the callouts use this machine's Japanese fonts) and `timeline_track_too_dense`.
3. Renders H.264. The default is `--crf 23`; raise it for a smaller file.
4. Writes one PNG per callout and zoom, at the seconds `build_project.py --beats` names.

Open every still:

- Is each callout readable and clear of the action?
- Is each zoom on the thing that changes, and is the cursor on the control it clicks?
- Is anything private visible, a setup screen left over, or text cut off?

Fix `props.json` and render again until the stills pass. The project folder also opens in HyperFrames' preview (`npx hyperframes@0.10.8 preview` in it) to scrub the edit. Changes made there are lost on the next render, so make lasting changes in `props.json`.

## 4. Attach it

Follow openscreen-demo step 8:

1. Check the size: 10 MB on a free plan.
2. Write the one-line description, with the video in its own paragraph.
3. Attach it with `gh pr comment <n> --body-file <md> --attach <video>.mp4` (`gh` 2.99.0 or later).

Never commit the video.

## What it does not do (yet)

- **Record.** A web take that openscreen-demo records as an OpenScreen window needs another recorder here. An iOS take (`simctl`) does not.
- **Transcribe.** Captions come from a file you give. A local Whisper (for example whisper.cpp) can produce one, but it is not wired in.
- **Sound.** The take is rendered muted, with no music or voiceover track.
- **Edit in an app with undo.** The preview shows the result, but edits are made to `props.json`.

## When it goes wrong

- **`no recording start`:** a web take or a plain video has no `recordingStartedAt`. Pass `--started`, or write it into `take.json`.
- **Zooms or the cursor sit beside the control:** the click positions are fractions of the page, not of the recorded window. Use the window-fraction events and the crop from `demo_take.py pointer`, or measure a click in a still.
- **The first click gets no zoom:** it happened in the first 0.5 s of the output. Add a zoom for it in `props.json` by hand.
- **`check error: font_family_without_font_face`:** a font other than the generated `DemoText` face was added to the page. Name installed fonts in `LOCAL_FONTS` in `build_project.py`.
- **Japanese text in the wrong font:** the callouts use the first installed of Hiragino Sans, Hiragino Kaku Gothic ProN, Noto Sans JP, Noto Sans CJK JP or Yu Gothic. Install one on a machine that has none of them.
- **Black or frozen frames:** the take has gaps where the screen did not change (a raw `simctl` or Maestro recording). The project uses a copy re-encoded at 30 fps; use that copy anywhere else, not the raw file.
