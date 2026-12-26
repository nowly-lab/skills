#!/usr/bin/env python3
"""Cut a reference video into Kling parts and join the results (30 fps, 720x1280, no sound).

footage.py scenes original.mp4                 -> first frame number of every scene
footage.py cut original.mp4 parts.json         -> inputs/<name>.mp4   parts.json: [{"name":"p1","seconds":3,"from":0,"to":59}]
footage.py join takes.json out.mp4             takes.json: [{"file":"results/p1.mp4","start":0.0,"end":0.9,"frames":16}]
`frames` is the length of that scene in the original, so words and cuts keep their places.
"""
import json, re, subprocess, sys
from pathlib import Path

SIZE = "scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,setsar=1"
X264 = ["-an", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p"]


def ffmpeg(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)


def scenes(video):
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", video, "-vf", "fps=30,select='gt(scene,0.2)',showinfo", "-f", "null", "-"], capture_output=True, text=True).stderr
    print([0] + [round(float(t) * 30) for t in re.findall(r"pts_time:([\d.]+)", log)])


def cut(video, parts):
    Path("inputs").mkdir(exist_ok=True)
    for p in json.loads(Path(parts).read_text()):
        n, s = p["to"] - p["from"], p["seconds"]
        out = Path("inputs") / f"{p['name']}.mp4"
        if out.exists():
            raise SystemExit(f"{out} exists; use a new name")
        ffmpeg("-i", video, "-vf", f"fps=30,trim=start_frame={p['from']}:end_frame={p['to']},setpts=(PTS-STARTPTS)*{s * 30 / n:.5f},fps=30,{SIZE},tpad=stop_mode=clone:stop_duration=1", "-frames:v", str(s * 30), *X264, str(out))
        print(out, f"{n} frames -> {s} s")


def join(takes, out):
    if Path(out).exists():
        raise SystemExit(f"{out} exists; use a new name")
    takes = json.loads(Path(takes).read_text())
    inputs, graph = [], ""
    for i, t in enumerate(takes):
        inputs += ["-i", t["file"]]
        k = t["frames"] / 30 / (t["end"] - t["start"])
        graph += f"[{i}:v]trim={t['start']}:{t['end']},setpts=(PTS-STARTPTS)*{k:.5f},fps=30,{SIZE},tpad=stop_mode=clone:stop_duration=1,trim=end_frame={t['frames']},setpts=PTS-STARTPTS[v{i}];"
    graph += "".join(f"[v{i}]" for i in range(len(takes))) + f"concat=n={len(takes)}[o]"
    ffmpeg(*inputs, "-filter_complex", graph, "-map", "[o]", *X264, out)
    print(out, sum(t["frames"] for t in takes), "frames")


if __name__ == "__main__":
    {"scenes": scenes, "cut": cut, "join": join}[sys.argv[1]](*sys.argv[2:])
