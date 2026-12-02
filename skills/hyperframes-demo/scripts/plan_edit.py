#!/usr/bin/env python3
"""Plan the edit of one demo take as props for build_project.py: trim, speed-ups, zooms, clicks, callouts, captions.

plan_edit.py <take.json> <take.mp4> <props.json> [--started MS] [--pointer events.json] [--crop x,y,w,h]
             [--captions captions.json] [--size 720] [--duration S]

take.json comes from openscreen-demo/scripts/demo_take.py (iOS or web). Its `callouts` (or, in an older
take, the `label:` of its Maestro `commands`) give the callouts; its `taps` give the clicks of an iOS take, already fractions of the video.
A web take records a window around the page: pass the window-fraction events and the crop that
`demo_take.py pointer` prints (`--pointer`, `--crop`). `--started` is the recording's start in epoch ms
(iOS: take.json's recordingStartedAt is used when it is not given).

Every time in props.json is in the source video's seconds; build_project.py maps them to output seconds
through `segments` (kept spans of the take, each with a playback rate).
"""
import argparse
import json
import math
import os
import subprocess
import sys

TRIM_MARGIN = 1.0      # keep this much still picture before the first action
TAIL = 2.5             # keep this much after the last action or callout start (a closing line needs 2.4 s)
WIDE_START = 0.5       # the output opens wide for at least this long before a zoom
ZOOM_LEAD = 1.0        # a zoom starts this long before its first click
ZOOM_HOLD = 1.5        # and holds this long after its last click
ZOOM_MIN = 1.5
GROUP_GAP = 3.0        # clicks closer than this in time ...
GROUP_DIST = 0.25      # ... and in space share one zoom
ZOOM_SCALE = 1.6
WAIT_MIN = 5.0         # a pause longer than this between actions is sped up
WAIT_RATE = 4.0
ZOOM_RAMP = 0.5        # the zoom-out time in build_project.py (ZOOM_RAMP there)
WAIT_KEEP = ZOOM_HOLD + ZOOM_RAMP  # normal speed on each side of a sped-up pause: a zoom ends before it
MIN_CALLOUT = 1.5
CALLOUT_BOTTOM, CALLOUT_TOP = 88, 12
PAD = 0.04             # padding around the picture, a fraction of its short side


def callouts_from(take, started, duration):
    """Callouts in video seconds. demo_take.py writes them as `callouts` (with `edit.callouts` carrying the
    keyboard rule's y); a take that still has Maestro's `commands` gets them from each `label:`."""
    out = []
    if "callouts" in take:
        ys = [c.get("y") for c in take.get("edit", {}).get("callouts", [])]
        for i, c in enumerate(take["callouts"]):
            y = ys[i] if i < len(ys) and ys[i] is not None else CALLOUT_BOTTOM
            out.append({"startSec": round((c["at"] - started) / 1000, 2), "text": c["text"], "y": y})
    else:
        keyboard_from = None
        for c in take.get("commands", []):
            command = c.get("command") or {}
            body = next((v for v in command.values() if v), {})
            at = c.get("metadata", {}).get("timestamp")
            if at is None or not isinstance(body, dict):
                continue
            sec = round((at - started) / 1000, 2)
            if keyboard_from is None and command.get("inputTextCommand") and take.get("platform") != "web":
                keyboard_from = sec  # the iOS keyboard is up: callouts move to the top
            if body.get("label"):
                up = keyboard_from is not None and sec >= keyboard_from
                out.append({"startSec": sec, "text": body["label"], "y": CALLOUT_TOP if up else CALLOUT_BOTTOM})
    out = [c for c in out if 0 <= c["startSec"] < duration]
    for i, c in enumerate(out):  # each runs until the next one starts, never past it
        nxt = out[i + 1]["startSec"] if i + 1 < len(out) else None
        end = nxt if nxt is not None else max(c["startSec"] + MIN_CALLOUT, duration - 0.1)
        c["endSec"] = round(min(duration, end), 2)
    return out


def clicks_from(take, started, pointer=None):
    """Clicks as {atSec, x, y} in fractions of the (uncropped) video."""
    src = [e for e in pointer if e.get("click")] if pointer is not None else take.get("taps", [])
    return [{"atSec": round((e["at"] - started) / 1000, 2), "x": round(e["x"], 4), "y": round(e["y"], 4)}
            for e in src]


def to_crop(clicks, crop):
    """Clicks in fractions of the cropped picture (the frame the viewer sees)."""
    if not crop:
        return clicks
    return [dict(c, x=round((c["x"] - crop["x"]) / crop["width"], 4),
                 y=round((c["y"] - crop["y"]) / crop["height"], 4)) for c in clicks]


def plan_zooms(clicks, first_kept):
    """One zoom per group of clicks close in time and space; the output opens wide for WIDE_START s."""
    groups = []
    for c in sorted(clicks, key=lambda c: c["atSec"]):
        g = groups[-1] if groups else None
        if g and c["atSec"] - g[-1]["atSec"] <= GROUP_GAP and \
                math.hypot(c["x"] - g[0]["x"], c["y"] - g[0]["y"]) <= GROUP_DIST:
            g.append(c)
        else:
            groups.append([c])
    zooms = []
    for g in groups:
        start = max(g[0]["atSec"] - ZOOM_LEAD, first_kept + WIDE_START)
        if zooms:
            start = max(start, zooms[-1]["endSec"])
        end = max(g[-1]["atSec"] + ZOOM_HOLD, start + ZOOM_MIN)
        if g[-1]["atSec"] < start:  # every click of the group happens before the zoom could start
            continue
        cx = sum(c["x"] for c in g) / len(g)
        cy = sum(c["y"] for c in g) / len(g)
        zooms.append({"startSec": round(start, 2), "endSec": round(end, 2),
                      "cx": round(min(max(cx, 0), 1), 3), "cy": round(min(max(cy, 0), 1), 3),
                      "scale": ZOOM_SCALE})
    return zooms


def plan_segments(actions, duration):
    """Kept spans: cut before the first action and after the last, and speed up long pauses."""
    if not actions:
        return [{"startSec": 0.0, "endSec": round(duration, 2), "rate": 1}]
    actions = sorted(actions)
    start = max(0.0, actions[0] - TRIM_MARGIN)
    end = min(duration, actions[-1] + TAIL)
    segs, cur = [], start
    for a, b in zip(actions, actions[1:]):
        if b - a > WAIT_MIN:
            fast_from, fast_to = a + WAIT_KEEP, b - WAIT_KEEP
            segs.append({"startSec": round(cur, 2), "endSec": round(fast_from, 2), "rate": 1})
            segs.append({"startSec": round(fast_from, 2), "endSec": round(fast_to, 2), "rate": WAIT_RATE})
            cur = fast_to
    segs.append({"startSec": round(cur, 2), "endSec": round(end, 2), "rate": 1})
    return segs


def output_size(src_w, src_h, crop, size):
    """Even picture dimensions with the cropped picture's aspect and `size` as the long side."""
    w = src_w * (crop["width"] if crop else 1)
    h = src_h * (crop["height"] if crop else 1)
    k = size / max(w, h)
    even = lambda v: max(2, int(round(v * k / 2)) * 2)
    return even(w), even(h)


def plan(take, video, src_w, src_h, duration, started=None, pointer=None, crop=None, captions=None, size=720):
    started = started if started is not None else take.get("recordingStartedAt")
    if started is None:
        raise ValueError("no recording start: pass --started (epoch ms) for a take without recordingStartedAt")
    clicks = [c for c in clicks_from(take, started, pointer) if 0 <= c["atSec"] <= duration]
    callouts = callouts_from(take, started, duration)
    segments = plan_segments([c["atSec"] for c in clicks] + [c["startSec"] for c in callouts], duration)
    last_end = segments[-1]["endSec"]
    for c in callouts:  # the last callout runs to the end of the kept video, never past it
        c["endSec"] = round(min(c["endSec"], last_end), 2)
    callouts = [c for c in callouts if c["endSec"] - c["startSec"] > 0.3]
    framed = to_crop(clicks, crop)
    width, height = output_size(src_w, src_h, crop, size)
    pad = int(round(min(width, height) * PAD / 2)) * 2
    return {
        "video": os.path.basename(video), "fps": 30, "durationSec": round(duration, 2),
        "crop": crop or {"x": 0, "y": 0, "width": 1, "height": 1},
        "segments": segments, "zooms": plan_zooms(framed, segments[0]["startSec"]),
        "clicks": framed, "callouts": callouts, "captions": captions or [],
        "output": {"width": width + 2 * pad, "height": height + 2 * pad, "pad": pad},
    }


def probe(video):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height:format=duration", "-of", "json", video],
                         check=True, capture_output=True, text=True).stdout
    d = json.loads(out)
    return d["streams"][0]["width"], d["streams"][0]["height"], float(d["format"]["duration"])


def parse_crop(text):
    x, y, w, h = (float(v) for v in text.split(","))
    return {"x": x, "y": y, "width": w, "height": h}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("take_json")
    p.add_argument("video")
    p.add_argument("props_json")
    p.add_argument("--started", type=int, help="recording start, epoch ms")
    p.add_argument("--pointer", help="JSON list (or {events}) of {at, x, y, click} in window fractions")
    p.add_argument("--crop", type=parse_crop, help="x,y,width,height: fractions of the video to keep")
    p.add_argument("--captions", help="JSON list of {startSec, endSec, text} in video seconds")
    p.add_argument("--size", type=int, default=720, help="long side of the output in pixels (default 720)")
    p.add_argument("--duration", type=float, help="video length in seconds (default: ffprobe)")
    a = p.parse_args(argv)
    with open(a.take_json) as f:
        take = json.load(f)
    pointer = captions = None
    if a.pointer:
        with open(a.pointer) as f:
            pointer = json.load(f)
        if isinstance(pointer, dict):
            pointer = pointer.get("events", [])
    if a.captions:
        with open(a.captions) as f:
            captions = json.load(f)
    w, h, duration = probe(a.video)
    props = plan(take, a.video, w, h, a.duration or duration, a.started, pointer, a.crop, captions, a.size)
    with open(a.props_json, "w") as f:
        json.dump(props, f, ensure_ascii=False, indent=1)
    kept = sum((s["endSec"] - s["startSec"]) / s["rate"] for s in props["segments"])
    print(json.dumps({"props": a.props_json, "outputSec": round(kept, 2), "zooms": len(props["zooms"]),
                      "clicks": len(props["clicks"]), "callouts": len(props["callouts"]),
                      "size": props["output"]}, ensure_ascii=False))


if __name__ == "__main__":
    sys.exit(main())
