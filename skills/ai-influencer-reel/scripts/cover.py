#!/usr/bin/env python3
"""Reel cover 1080x1920 from one frame: cover.py reel.mp4 SECONDS out.jpg --small "一言" --big "品名\n2行目" [--y 1130] [--zoom 1] [--shift "50% 50%"] [--move 0]
Use the footage without captions. CHROME = path of another Chrome or Chromium.
The profile grid shows only the middle 3:4 (y 240-1680), so the words stay inside it. Also writes out-grid.jpg, that crop at phone size."""
import argparse, base64, html, os, subprocess, tempfile
from pathlib import Path
CHROME = os.environ.get("CHROME") or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument("video"); a.add_argument("seconds", type=float); a.add_argument("out")
a.add_argument("--small", required=True); a.add_argument("--big", required=True)
a.add_argument("--y", type=int, default=1130, help="top of the words"); a.add_argument("--zoom", type=float, default=1); a.add_argument("--shift", default="50% 50%", help="CSS point kept in place when zooming"); a.add_argument("--move", type=int, default=0, help="move the picture down (px)")
a = a.parse_args(); out = Path(a.out)
if out.exists(): raise SystemExit(f"{out} exists; use a new name")
with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a.seconds), "-i", a.video, "-frames:v", "1", "-vf", "scale=1080:1920:flags=lanczos,unsharp=5:5:0.4", str(t/"f.png")], check=True)
    big = a.big.replace("\\n", "\n").split("\n"); size = min(122, int(860 / max(map(len, big))))
    img = base64.b64encode((t/"f.png").read_bytes()).decode()
    (t/"c.html").write_text(f"""<meta charset=utf-8><style>*{{margin:0}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#222;color:#fff;font-family:"Hiragino Mincho ProN","Yu Mincho","Noto Serif CJK JP",serif;text-align:center}}
img{{position:absolute;inset:0;width:1080px;height:1920px;transform:translateY({a.move}px) scale({a.zoom});transform-origin:{a.shift}}}
.g{{position:absolute;inset:0;background:linear-gradient(transparent {a.y-330}px,rgba(38,32,26,.46) {a.y+40}px,rgba(38,32,26,.5))}}
.w{{position:absolute;top:{a.y}px;left:0;right:0;text-shadow:0 2px 5px rgba(30,24,18,.55),0 0 26px rgba(30,24,18,.6)}}
.s{{font-size:54px;font-weight:600;letter-spacing:4px}}.l{{width:760px;height:3px;background:#fff;margin:26px auto 30px}}.b{{font-size:{size}px;font-weight:600;line-height:1.24;letter-spacing:3px}}</style>
<img src="data:image/png;base64,{img}"><div class=g></div><div class=w><div class=s>{html.escape(a.small)}</div><div class=l></div>{"".join(f"<div class=b>{html.escape(b)}</div>" for b in big)}</div>""")
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=1", f"--user-data-dir={t/'p'}", "--window-size=1080,1920", f"--screenshot={t/'c.png'}", str(t/"c.html")], check=True, capture_output=True, timeout=50)
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(t/"c.png"), "-q:v", "2", str(out)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-vf", "crop=1080:1440:0:240,scale=360:-1", "-q:v", "3", str(out.with_name(out.stem + "-grid.jpg"))], check=True)
print("saved", out)
