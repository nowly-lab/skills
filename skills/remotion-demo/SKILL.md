---
name: remotion-demo
description: "Edit a recorded demo take into a short video with Remotion, using scripts and the command line only, with no MCP server: cut the dead time, speed up waits, zoom on each click with a drawn cursor, add callouts, captions and blurs, and export an MP4 for a pull request. Use when a demo video must be edited but OpenScreen's MCP tools are unavailable or not allowed, or when asked to edit a demo with Remotion or without an MCP."
---

# Edit a demo take with Remotion

You turn one recorded take into the same kind of video [openscreen-demo](../openscreen-demo/SKILL.md) makes (trim, speed-up, zoom on clicks, cursor, callouts, captions, export), but every step is a script or a CLI command, so it works where MCP servers are restricted. The edit is data (`props.json`); a small Remotion project renders it frame by frame, so the same props always give the same video.

Recording is not part of this skill. Take the take from openscreen-demo's `scripts/demo_take.py` (an iOS take needs no OpenScreen) or any video you already have.

In commands, `<skill>` is this skill's folder and `<out>` is the take's folder. Keep the rendered video in a folder that lasts, not in a repository.

## 1. Set up

Once per machine: Node.js 18 or later (22.6 or later to run the template's tests), `ffmpeg`/`ffprobe`, `rsync` and Python 3. `scripts/render_demo.sh` copies `template/` to `$REMOTION_DEMO_HOME` (default `~/.cache/remotion-demo`) and runs `npm install` there the first time (about 250 packages, a few seconds); Remotion downloads its own headless Chrome on the first render.

**License.** Remotion is free for individuals and for companies of up to 3 people; a larger company needs a Remotion company license. Check before adopting it for a team.

## 2. Plan the edit

```bash
python3 <skill>/scripts/plan_edit.py <out>/take.json <out>/take.mp4 <out>/props.json [options]
```

- **iOS take** (`demo_take.py ios`): no options. The taps are already fractions of the video and `take.json` has `recordingStartedAt`.
- **Web take**: the take is a browser window, so pass what `demo_take.py pointer` prints for it: `--pointer <file with its events>` (`{"events": [...]}` or the bare list), `--crop <x,y,width,height>` from its `cropRegion`, and `--started <recordingStartedAt in epoch ms>`.
- **A video with no `take.json`**: write one with `"recordingStartedAt": 0`, the clicks as `taps` (`{"at": <ms>, "x": <fraction>, "y": <fraction>}`) and the callouts as `commands` (`{"command": {"tapOnElement": {"label": "<text>"}}, "metadata": {"timestamp": <ms>}}`).
- `--captions <file>`: a narrated take's captions, `[{"startSec", "endSec", "text"}]` in video seconds.
- `--size 720`: the long side of the picture; the output adds a 4% frame around it (720 keeps a 30 s pull request video around 1 MB; 1080 for a launch clip).

It prints the output length and the counts. What it decides, from the take's own log:

| Effect | Rule |
|---|---|
| Trim | Cut up to 1 s before the first click or callout, and 2 s after the last one. |
| Speed | A pause over 5 s between actions plays at 4×, keeping 2 s at normal speed on each side, so a zoom eases out before the speed-up. |
| Zoom | Clicks within 3 s and a quarter of the frame of each other share one zoom (1.6×), from 1 s before the first to 1.5 s after the last. The first 0.5 s stays wide; consecutive zooms pan from one to the next. |
| Cursor | A cursor moves to each click over 0.6 s and ripples on it. |
| Callouts | One per Maestro `label:`, shown until the next one starts (never two at once; one followed by the next within 0.3 s is dropped); near the bottom, or near the top once text input began on iOS (the keyboard is up). |

Every time in `props.json` is in the take's own seconds, so edit it by hand when a rule is wrong: move or remove a zoom (`cx`, `cy` are fractions of the cropped picture, `scale` its magnification), retime a callout, or add a blur over anything private: `"blurs": [{"startSec", "endSec", "x", "y", "width", "height"}]`, fractions of the cropped picture, so it stays on what it hides while a zoom moves the picture.

## 3. Render and check

```bash
bash <skill>/scripts/render_demo.sh <out>/props.json <out>/take.mp4 <video>.mp4 --stills <out>/stills
```

Run one render at a time per `$REMOTION_DEMO_HOME`. It re-encodes the take to a constant 30 fps, renders H.264 (`--crf 23`; raise it for a smaller file) and writes one PNG per callout and zoom (`scripts/beat_frames.py` names their frames). Open every still:

- Is each callout readable and clear of the action?
- Is each zoom on the thing that changes, and the cursor on the control it clicks?
- Is anything private visible, a setup screen left over, or text cut off?

Fix `props.json` and render again until it holds. To scrub the edit interactively, run `npx remotion studio src/index.ts` in `$REMOTION_DEMO_HOME/project` with the take in its `public/` folder.

## 4. Attach it

As openscreen-demo step 8: check the size (10 MB on a free plan), write the one-line description and the video in its own paragraph, and attach it with `gh pr comment <n> --body-file <md> --attach <video>.mp4` (`gh` 2.99.0 or later). Never commit the video.

## What it does not do (yet)

- **Record.** A web take that openscreen-demo records as an OpenScreen window needs another recorder here; an iOS take (`simctl`) does not.
- **Transcribe.** Captions come from a file you give. A local Whisper (for example whisper.cpp) can produce one; it is not wired in.
- **Sound.** The take is rendered muted, with no music or voiceover track.
- **Live editing in an app with undo.** The Remotion Studio previews the props; edits are made to `props.json`.

## When it goes wrong

- **`no recording start`:** a web take or a plain video has no `recordingStartedAt`. Pass `--started`, or write it into `take.json`.
- **Zooms or the cursor sit beside the control:** the click positions are fractions of the page, not of the recorded window. Use the window-fraction events from `demo_take.py pointer` and its crop, or measure a click in a still.
- **The first click gets no zoom:** it happened in the first 0.5 s of the output. Add a zoom for it in `props.json` by hand.
- **Black or frozen frames:** the take has gaps where the screen did not change (a raw `simctl` or Maestro recording). The render script re-encodes at 30 fps; use its copy, not the raw file, anywhere else.
- **Japanese text in the wrong font:** the callouts use the system's Japanese fonts (Hiragino on macOS, Noto Sans JP on Linux). Install one on a machine without them.
