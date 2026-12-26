#!/usr/bin/env python3
"""Replace person and props in video parts with Kling (fal.ai queue).

jobs.json: [{"name":"p1","video":"o1.mp4","images":["closed.png","side.jpg"],"seconds":3,"prompt":"Edit @Video1. ..."}]
The key is FAL_KEY in the environment. Without --run it only checks the files and prints the price. Results: results/<name>.mp4; ledger.jsonl keeps every paid job.
"""
import argparse, base64, json, os, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

MODEL = "kling/v4/video-to-video/edit"
RATE = 0.094 * 2  # USD per second, input + output
MIME = {".png": "image/png", ".jpg": "image/jpeg", ".mp4": "video/mp4"}


def uri(p):
    p = Path(p)
    return f"data:{MIME[p.suffix]};base64," + base64.b64encode(p.read_bytes()).decode()


def request(key, url, body=None):
    if not url.startswith("https://queue.fal.run/"):
        raise SystemExit("unexpected host")
    r = urllib.request.Request(url, None if body is None else json.dumps(body).encode(), {
        "Authorization": "Key " + key, "Content-Type": "application/json",
        "X-Fal-Object-Lifecycle-Preference": json.dumps({"expiration_duration_seconds": 86400})})
    try:
        with urllib.request.urlopen(r, timeout=120) as x:
            return json.load(x)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{e.code} " + e.read()[:600].decode(errors="replace"))


def run(key, job, ledger):
    q = request(key, "https://queue.fal.run/" + MODEL, {
        "prompt": job["prompt"], "video_url": uri(job["video"]), "image_urls": [uri(i) for i in job["images"]],
        "duration": job["seconds"], "resolution": "720p"})
    with ledger.open("a") as f:
        f.write(json.dumps({"name": job["name"], "usd": round(job["seconds"] * RATE, 3), "id": q["request_id"]}) + "\n")
    start = time.time()
    while request(key, q["status_url"])["status"] != "COMPLETED":
        if time.time() - start > 1500:
            raise RuntimeError("still running; the id is in ledger.jsonl")
        time.sleep(5)
    out = Path("results") / f"{job['name']}.mp4"
    with urllib.request.urlopen(request(key, q["response_url"])["video"]["url"], timeout=120) as x:
        out.write_bytes(x.read())
    return f"done in {time.time() - start:.0f} s: {out}"


def raise_no_key():
    raise SystemExit("set FAL_KEY")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("jobs"); a.add_argument("--cap", type=float, required=True, help="total USD allowed in this folder")
    a.add_argument("--run", action="store_true")
    a = a.parse_args()
    jobs = json.loads(Path(a.jobs).read_text())
    ledger = Path("ledger.jsonl")
    spent = sum(json.loads(l)["usd"] for l in ledger.read_text().splitlines()) if ledger.exists() else 0
    cost = sum(j["seconds"] for j in jobs) * RATE
    for j in jobs:
        for f in [j["video"], *j["images"]]:
            if not Path(f).is_file():
                raise SystemExit(f"{j['name']}: missing {f}")
            if Path(f).suffix not in MIME:
                raise SystemExit(f"{j['name']}: use .jpg, .png or .mp4, not {f}")
        if not 3 <= j["seconds"] <= 30:
            raise SystemExit(f"{j['name']}: Kling takes 3-30 s")
        if (Path("results") / f"{j['name']}.mp4").exists():
            raise SystemExit(f"{j['name']}: result exists; use a new name")
    print(f"{len(jobs)} parts, ${cost:.2f}; already spent here ${spent:.2f}; cap ${a.cap:.2f}")
    if spent + cost > a.cap:
        raise SystemExit("over the cap")
    if not a.run:
        return
    key = os.environ.get("FAL_KEY") or raise_no_key()
    Path("results").mkdir(exist_ok=True)
    failed = False
    with ThreadPoolExecutor(6) as pool:
        for j, f in [(j, pool.submit(run, key, j, ledger)) for j in jobs]:
            try:
                print(j["name"], f.result(), flush=True)
            except Exception as e:
                failed = True
                print(j["name"], "FAILED", e, flush=True)
    raise SystemExit(failed)


if __name__ == "__main__":
    main()
