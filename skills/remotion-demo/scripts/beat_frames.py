#!/usr/bin/env python3
"""Print `<output frame> <name>` for each callout and zoom in props.json, to render stills of the edit.

beat_frames.py <props.json>

The output frame of a source second follows the kept segments and their rates, the same way the
Remotion composition (template/src/timeline.ts) maps frames to the take's seconds.
"""
import json
import sys


def segment_frames(s, fps):
    return max(1, round((s["endSec"] - s["startSec"]) / s["rate"] * fps))


def output_frame(props, sec):
    """The first output frame showing source second `sec` (clamped into the kept video)."""
    fps, frame = props["fps"], 0
    for s in props["segments"]:
        n = segment_frames(s, fps)
        if sec < s["startSec"]:
            return frame
        if sec < s["endSec"]:
            return frame + min(n - 1, int((sec - s["startSec"]) / s["rate"] * fps + 1e-6))
        frame += n
    return max(0, frame - 1)


def beats(props):
    out = []
    for i, c in enumerate(props["callouts"]):
        out.append((output_frame(props, c["startSec"] + min(0.8, (c["endSec"] - c["startSec"]) / 2)), f"callout{i + 1}"))
    for i, z in enumerate(props["zooms"]):
        out.append((output_frame(props, (z["startSec"] + z["endSec"]) / 2), f"zoom{i + 1}"))
    return sorted(out)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    with open(argv[0]) as f:
        props = json.load(f)
    for frame, name in beats(props):
        print(frame, name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
