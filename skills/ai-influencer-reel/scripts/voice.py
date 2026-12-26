#!/usr/bin/env python3
"""reel.json -> public/voice/<voice>/NN.wav (picked ElevenLabs takes, or Gemini TTS) and src/data.json for Remotion. Run in the Remotion folder.

Existing raw recordings are reused; delete one to record that line again.
"""
import argparse, array, base64, json, os, subprocess, time, urllib.request, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-tts-preview:generateContent"
STYLE = "20代の女性が、友達にスマホで話しかけるように、自然で明るく、少し早口で、力を抜いて読む。ナレーター口調や大げさな抑揚にしない: "
GEMINI = ("Aoede", "Leda")  # Gemini voices tried for this; add others here
FPS, RATE, FASTEST = 30, 24000, 1.2


def record(text, voice, path):
    body = json.dumps({"contents": [{"parts": [{"text": STYLE + text}]}], "generationConfig": {
        "responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}).encode()
    for attempt in range(3):
        try:
            r = urllib.request.Request(URL, body, {"x-goog-api-key": os.environ["GEMINI_API_KEY"], "Content-Type": "application/json"})
            d = json.load(urllib.request.urlopen(r, timeout=45))
            break
        except OSError:
            if attempt == 2:
                raise
            time.sleep(2)
    pcm = array.array("h", base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]))
    loud = [i for i, x in enumerate(pcm) if abs(x) > 500]
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
        w.writeframes(pcm[max(0, loud[0] - 600):loud[-1] + 1800].tobytes())


def main():
    a = argparse.ArgumentParser()
    a.add_argument("reel"); a.add_argument("--voice", default="Aoede")
    a = a.parse_args()
    reel = json.loads(Path(a.reel).read_text())
    folder = Path("public/voice") / a.voice
    folder.mkdir(parents=True, exist_ok=True)
    raw = [folder / f"{i:02d}-raw.wav" for i in range(len(reel["lines"]))]
    if a.voice not in GEMINI and not all(p.exists() for p in raw):
        raise SystemExit(f"{a.voice} is not a Gemini voice: record it with eleven.py takes and pick first")
    with ThreadPoolExecutor(6) as pool:
        list(pool.map(lambda x: record(x[0]["say"], a.voice, x[1]), [(l, p) for l, p in zip(reel["lines"], raw) if not p.exists()]))
    out, end = [], 0
    for i, (line, path) in enumerate(zip(reel["lines"], raw)):
        with wave.open(str(path)) as w:
            seconds = w.getnframes() / w.getframerate()
        start = max(line["from"] + 1, end + 1)
        need = seconds / max(0.1, (line["to"] - start) / FPS)
        speed = max(1, min(FASTEST, need))
        name = f"voice/{a.voice}/{i:02d}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(path), "-af", f"atempo={speed:.3f},loudnorm=I=-16:TP=-2,aresample=48000", "-ac", "2", f"public/{name}"], check=True)
        frames = round(seconds / speed * FPS)
        caps, t, total = [], start, sum(map(len, line["caps"])) or 1
        for k, text in enumerate(line["caps"]):
            stop = start + frames + 4 if k == len(line["caps"]) - 1 else round(t + frames * len(text) / total)
            caps.append({"t": text, "from": t, "to": stop}); t = stop
        if out and out[-1]["caps"]:
            out[-1]["caps"][-1]["to"] = min(out[-1]["caps"][-1]["to"], start)
        out.append({"src": name, "from": start, "caps": caps}); end = start + frames
        print(f"{i:02d} scene {line['from']}-{line['to']} voice {start}-{end} x{speed:.2f}{' LONG: shorten the words' if need > FASTEST else ''}")
    keep = {k: reel[k] for k in ("video", "videoFrames", "handle", "end", "endSub")}
    Path("src/data.json").write_text(json.dumps({**keep, "lines": out, "frames": max(reel["videoFrames"] + 80, end + 12)}, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
