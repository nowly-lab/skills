#!/usr/bin/env python3
"""Write a HyperFrames project that plays one demo take edited as props.json says.

build_project.py <props.json> <take.mp4> <project-dir>      writes <project-dir>/index.html and assets/
build_project.py --beats <props.json>                         prints `<output second> <name>` per callout and zoom

props.json comes from plan_edit.py; its times are the take's own seconds. Here everything becomes output
seconds: each kept segment is one timed <video> (data-media-start, data-playback-rate), callouts, captions
and blurs are timed elements, and the zoom and the drawn cursor are set on every frame from a `hf-seek`
listener, so the project needs no animation library and fetches nothing when it renders.
"""
import html
import json
import os
import shutil
import subprocess
import sys

ZOOM_RAMP = 0.5     # output seconds to ease into and out of a zoom (plan_edit.py keeps pauses clear of it)
CURSOR_MOVE = 0.6   # output seconds the cursor travels before a click
RIPPLE = 0.5        # output seconds a click ripple lasts
# The callouts' face: the first of these installed on the rendering machine (renders run locally).
LOCAL_FONTS = ["Hiragino Sans", "Hiragino Kaku Gothic ProN", "Noto Sans JP", "Noto Sans CJK JP", "Yu Gothic"]
FONT_FACE = ", ".join(f'local("{f}")' for f in LOCAL_FONTS)


def _r(v):
    return round(v, 3)


def output_sec(segments, sec):
    """The output second showing source second `sec`, clamped into the kept video."""
    out = 0.0
    for s in segments:
        if sec < s["startSec"]:
            return _r(out)
        if sec < s["endSec"]:
            return _r(out + (sec - s["startSec"]) / s["rate"])
        out += (s["endSec"] - s["startSec"]) / s["rate"]
    return _r(out)


def timed(props):
    """props.json with every time moved to output seconds."""
    segs = props["segments"]
    at = lambda sec: output_sec(segs, sec)
    videos, start = [], 0.0
    for s in segs:
        d = (s["endSec"] - s["startSec"]) / s["rate"]
        videos.append({"start": _r(start), "duration": _r(d), "mediaStart": s["startSec"], "rate": s["rate"]})
        start += d
    span = lambda items, **keep: [dict({"start": at(i["startSec"]), "end": at(i["endSec"])},
                                       **{k: i[k] for k in keep}) for i in items]
    return {
        "duration": _r(start), "videos": videos,
        "zooms": [dict(z, start=at(z["startSec"]), end=at(z["endSec"])) for z in props["zooms"]],
        "clicks": [{"at": at(c["atSec"]), "x": c["x"], "y": c["y"]} for c in props["clicks"]],
        "callouts": span(props["callouts"], text=1, y=1),
        "captions": span(props.get("captions", []), text=1),
        "blurs": span(props.get("blurs", []), x=1, y=1, width=1, height=1),
    }


def beats(t):
    """`(output second, name)` for a snapshot of each callout and zoom."""
    out = [(_r(c["start"] + min(0.8, (c["end"] - c["start"]) / 2)), f"callout{i + 1}")
           for i, c in enumerate(t["callouts"])]
    out += [(_r((z["start"] + z["end"]) / 2), f"zoom{i + 1}") for i, z in enumerate(t["zooms"])]
    return sorted(out)


SEEK = """
const ease = (k) => (k <= 0 ? 0 : k >= 1 ? 1 : k * k * (3 - 2 * k));
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
const framing = (scale, cx, cy) => ({ scale,
  tx: clamp(0.5 - cx * scale, 1 - scale, 0), ty: clamp(0.5 - cy * scale, 1 - scale, 0) });
// Zoom at output second t; a zoom that starts within RAMP of the last one's end pans over from it.
function zoomAt(t) {
  const zs = EDIT.zooms;
  for (let i = 0; i < zs.length; i++) {
    const z = zs[i], prev = zs[i - 1], next = zs[i + 1];
    const chainedIn = prev && z.start - prev.end < EDIT.ramp;
    const chainedOut = next && next.start - z.end < EDIT.ramp;
    const until = chainedOut ? next.start : z.end + EDIT.ramp;
    if (t < z.start || t >= until) continue;
    if (t > z.end) return chainedOut ? framing(z.scale, z.cx, z.cy)
      : framing(1 + (z.scale - 1) * (1 - ease((t - z.end) / EDIT.ramp)), z.cx, z.cy);
    const k = ease((t - z.start) / EDIT.ramp);
    if (chainedIn) return framing(prev.scale + (z.scale - prev.scale) * k,
      prev.cx + (z.cx - prev.cx) * k, prev.cy + (z.cy - prev.cy) * k);
    return framing(1 + (z.scale - 1) * k, z.cx, z.cy);
  }
  return { scale: 1, tx: 0, ty: 0 };
}
// Cursor position at t, moving to each click, and how far into its ripple (0..1, or -1).
function cursorAt(t) {
  const cs = EDIT.clicks;
  if (!cs.length) return null;
  const n = cs.findIndex((c) => c.at >= t);
  const prev = n === -1 ? cs[cs.length - 1] : cs[n - 1];
  let x = prev ? prev.x : 0.5, y = prev ? prev.y : 0.6;
  if (n !== -1) {
    const to = cs[n], from = prev || { x: 0.5, y: 0.6 };
    const k = ease((t - (to.at - EDIT.move)) / EDIT.move);
    x = from.x + (to.x - from.x) * k; y = from.y + (to.y - from.y) * k;
  }
  const since = prev ? t - prev.at : -1;
  return { x, y, ripple: since >= 0 && since < EDIT.ripple ? since / EDIT.ripple : -1 };
}
const picture = document.getElementById("picture");
const cursor = document.getElementById("cursor");
const ripple = document.getElementById("ripple");
function renderAt(t) {
  const z = zoomAt(t);
  picture.style.transform = `translate(${z.tx * EDIT.pw}px, ${z.ty * EDIT.ph}px) scale(${z.scale})`;
  const c = cursorAt(t);
  if (!c) return;
  cursor.style.transform = `translate(${c.x * EDIT.pw}px, ${c.y * EDIT.ph}px)`;
  ripple.style.opacity = c.ripple < 0 ? 0 : 1 - c.ripple;
  ripple.style.transform = `scale(${c.ripple < 0 ? 0 : 0.3 + c.ripple * 0.9})`;
}
window.addEventListener("hf-seek", (e) => renderAt(e.detail.time));
renderAt(0);
"""


def page(props, t):
    W, H, pad = props["output"]["width"], props["output"]["height"], props["output"].get("pad", 0)
    pw, ph = W - 2 * pad, H - 2 * pad
    crop = props["crop"]
    vw, vh = pw / crop["width"], ph / crop["height"]
    unit = min(W, H) / 100
    esc = lambda s: html.escape(str(s), quote=True)
    video_style = (f"position:absolute;left:{_r(-crop['x'] * vw)}px;top:{_r(-crop['y'] * vh)}px;"
                   f"width:{_r(vw)}px;height:{_r(vh)}px;object-fit:fill")
    videos = "\n".join(
        f'        <video id="v{i}" class="clip" src="assets/{esc(props["video"])}" muted playsinline '
        f'data-start="{v["start"]}" data-duration="{v["duration"]}" data-media-start="{v["mediaStart"]}" '
        f'data-playback-rate="{v["rate"]}" data-track-index="0" style="{video_style}"></video>'
        for i, v in enumerate(t["videos"]))
    blurs = "\n".join(
        f'        <div id="blur{i}" class="clip blur" data-start="{b["start"]}" data-duration="{_r(b["end"] - b["start"])}" '
        f'data-track-index="1" style="left:{_r(b["x"] * pw)}px;top:{_r(b["y"] * ph)}px;'
        f'width:{_r(b["width"] * pw)}px;height:{_r(b["height"] * ph)}px"></div>'
        for i, b in enumerate(t["blurs"]))
    texts = []
    for kind, items, size, weight in (("callout", t["callouts"], 4.2, 700), ("caption", t["captions"], 3.2, 500)):
        for i, c in enumerate(items):
            y = c.get("y", 94)
            texts.append(
                f'    <div id="{kind}{i + 1}" class="clip text" data-start="{c["start"]}" '
                f'data-duration="{_r(c["end"] - c["start"])}" data-track-index="{3 if kind == "callout" else 4}" '
                f'data-layout-allow-overlap style="top:{y}%"><span style="font-size:{_r(unit * size)}px;'
                f'font-weight:{weight}">{esc(c["text"])}</span></div>')
    edit = {"zooms": t["zooms"], "clicks": t["clicks"], "pw": pw, "ph": ph,
            "ramp": ZOOM_RAMP, "move": CURSOR_MOVE, "ripple": RIPPLE}
    edit_json = json.dumps(edit, ensure_ascii=False).replace("</", "<\\/")
    cursor = "" if not t["clicks"] else f"""
        <div id="cursor" style="position:absolute;left:0;top:0">
          <div id="ripple" style="position:absolute;width:{_r(unit * 8)}px;height:{_r(unit * 8)}px;left:{_r(-unit * 4)}px;top:{_r(-unit * 4)}px;border-radius:50%;border:{_r(unit * 0.5)}px solid #fff;background:rgba(80,140,255,0.35);opacity:0"></div>
          <svg width="{_r(unit * 4)}" height="{_r(unit * 4)}" viewBox="0 0 24 24" style="position:absolute;left:{_r(-unit * 0.4)}px;top:{_r(-unit * 0.2)}px;filter:drop-shadow(0 1px 2px rgba(0,0,0,0.5))"><path d="M3 2 L3 20 L8 15 L11.5 22 L14.5 20.5 L11 13.5 L18 13.5 Z" fill="#111" stroke="#fff" stroke-width="1.5" stroke-linejoin="round"/></svg>
        </div>"""
    seek = SEEK if t["clicks"] else SEEK.replace(
        "  const c = cursorAt(t);\n  if (!c) return;", "  const c = null;\n  if (!c) return;")
    return f"""<!doctype html>
<html lang="ja">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <style>
      @font-face {{ font-family: "DemoText"; font-weight: 300 900; src: {FONT_FACE}; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #1e2a4a; }}
      #bg {{ position: absolute; inset: 0; background: linear-gradient(135deg, #1e2a4a 0%, #3b2f5c 55%, #5b3a5e 100%); }}
      #frame {{ position: absolute; left: {pad}px; top: {pad}px; width: {pw}px; height: {ph}px; overflow: hidden;
               border-radius: {_r(unit * 1.6)}px; box-shadow: 0 {_r(unit)}px {_r(unit * 4)}px rgba(0,0,0,0.45); background: #000; }}
      #picture {{ position: absolute; left: 0; top: 0; width: {pw}px; height: {ph}px; transform-origin: 0 0; }}
      .blur {{ position: absolute; backdrop-filter: blur({_r(unit * 1.5)}px); background: rgba(128,128,128,0.25); border-radius: {_r(unit * 0.6)}px; }}
      .text {{ position: absolute; left: 0; right: 0; transform: translateY(-50%); display: flex; justify-content: center; }}
      .text span {{ font-family: "DemoText", sans-serif; color: #fff; background: rgba(0,0,0,0.72); padding: 0.35em 0.8em;
                   border-radius: 0.4em; max-width: 86%; text-align: center; line-height: 1.35; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-no-timeline data-start="0" data-duration="{t["duration"]}" data-width="{W}" data-height="{H}">
    <div id="bg"></div>
    <div id="frame">
      <div id="picture" data-layout-allow-overflow>
{videos}
{blurs}{cursor}
      </div>
    </div>
{chr(10).join(texts)}
    </div>
    <script>
const EDIT = {edit_json};
{seek}
    </script>
  </body>
</html>
"""


def build(props, project, take=None):
    """Write project/index.html and copy the take (re-encoded to a constant 30 fps) to project/assets/."""
    os.makedirs(os.path.join(project, "assets"), exist_ok=True)
    t = timed(props)
    with open(os.path.join(project, "index.html"), "w", encoding="utf-8") as f:
        f.write(page(props, t))
    if take:
        dst = os.path.join(project, "assets", props["video"])
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", take, "-vf", "fps=30", "-an", "-c:v", "libx264",
                        "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", dst], check=True)
    return t


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) == 2 and argv[0] == "--beats":
        with open(argv[1]) as f:
            for sec, name in beats(timed(json.load(f))):
                print(sec, name)
        return 0
    if len(argv) != 3:
        print(__doc__, file=sys.stderr)
        return 2
    with open(argv[0]) as f:
        props = json.load(f)
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg is needed to prepare the take")
    t = build(props, argv[2], argv[1])
    print(json.dumps({"project": argv[2], "durationSec": t["duration"], "videos": len(t["videos"]),
                      "zooms": len(t["zooms"]), "callouts": len(t["callouts"])}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
