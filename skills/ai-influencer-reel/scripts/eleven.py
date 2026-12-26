#!/usr/bin/env python3
"""ElevenLabs voice and music for a reel. Run in the Remotion folder. The key is ELEVENLABS_API_KEY in the environment.

eleven.py takes reel.json --voice-file voice.json --set a [--only 2,7] [--stability 0]   record one take per line
eleven.py pick reel.json --name MyVoice 0=a 1=b ...                                         copy chosen takes for voice.py
eleven.py clone sample.mp3 voice.json --name myvoice --consent "who agreed, when, to what"  only with the speaker's consent
eleven.py music "prompt" bgm.mp3 --seconds 30
eleven.py mix reel.mp4 bgm.mp3 out.mp4                                                   music ducks under the voice

Each line of reel.json: "say" = plain words, "read" = the same words with v3 tags, e.g. "[excited] 水切りもラク！".
"""
import argparse, array, json, math, os, shutil, subprocess, sys, urllib.error, urllib.request, uuid, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

WHISPER = Path(os.environ.get("WHISPER_MODEL") or "no-model")
TRIM = "silenceremove=start_periods=1:start_threshold=-42dB"


def key():
    if not os.environ.get("ELEVENLABS_API_KEY"):
        raise SystemExit("set ELEVENLABS_API_KEY")
    return os.environ["ELEVENLABS_API_KEY"]


def call(k, path, body, ctype="application/json"):
    r = urllib.request.Request("https://api.elevenlabs.io" + path, body, {"xi-api-key": k, "Content-Type": ctype})
    try:
        return urllib.request.urlopen(r, timeout=100).read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{path}: {e.code} {e.read()[:400].decode(errors='replace')}")


def new(path):
    if Path(path).exists():
        raise SystemExit(f"{path} exists; use a new name")
    return Path(path)


def clone(a):
    out, b = new(a.out), uuid.uuid4().hex
    body = "".join(f'--{b}\r\nContent-Disposition: form-data; name="{n}"\r\n\r\n{v}\r\n' for n, v in (("name", a.name), ("remove_background_noise", str(a.denoise).lower()))).encode()
    body += f'--{b}\r\nContent-Disposition: form-data; name="files"; filename="sample.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode() + Path(a.sample).read_bytes() + f"\r\n--{b}--\r\n".encode()
    d = json.loads(call(key(), "/v1/voices/add", body, "multipart/form-data; boundary=" + b))
    out.write_text(json.dumps({**d, "consent": a.consent}, ensure_ascii=False)); print("saved", out)


def pitch(path):
    """median Hz, range in semitones, rise of the last part against the part before it (semitones)"""
    with wave.open(str(path)) as w:
        rate, x = w.getframerate(), array.array("h", w.readframes(w.getnframes()))
    x, rate = x[::3], rate / 3
    size, f = int(rate * .04), []
    for p in range(0, len(x) - 2 * size, int(rate * .015)):
        y = x[p:p + 2 * size]
        if sum(v * v for v in y[:size]) / size < 600 ** 2:
            continue
        best = max(range(int(rate / 500), int(rate / 140)), key=lambda t: sum(y[i] * y[i + t] for i in range(0, size, 2)))
        f.append(rate / best)
    if len(f) < 20:
        return 0, 0, 0
    med = sorted(f)[len(f) // 2]
    st = [12 * math.log2(v / med) for v in f]
    s, m = sorted(st), lambda v: sorted(v)[len(v) // 2]
    return med, s[len(s) * 9 // 10] - s[len(s) // 10], m(st[-8:]) - m(st[-24:-8] or st)


def heard(path):
    if not (shutil.which("whisper-cli") and WHISPER.exists()):
        return "(not transcribed: needs whisper-cli and WHISPER_MODEL)"
    tmp = path.with_suffix(".16k.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(path), "-ar", "16000", str(tmp)], check=True)
    text = subprocess.run(["whisper-cli", "-t", "2", "-m", str(WHISPER), "-l", "ja", "-nt", "-f", str(tmp)], capture_output=True, text=True).stdout
    tmp.unlink()
    return "".join(text.split())


def takes(a):
    lines, voice, k = json.loads(Path(a.reel).read_text())["lines"], json.loads(Path(a.voice_file).expanduser().read_text())["voice_id"], key()
    Path("takes").mkdir(exist_ok=True)
    todo = [int(i) for i in a.only.split(",")] if a.only else range(len(lines))

    def one(i):
        l, mp3 = lines[i], Path(f"takes/{i:02d}{a.set}.mp3")
        text, note = l.get("read", l["say"]), mp3.with_suffix(".txt")
        if mp3.exists() and note.exists() and note.read_text() != text:
            raise RuntimeError(f"{mp3} was recorded with other words; use a new --set")
        if not mp3.exists():
            mp3.write_bytes(call(k, f"/v1/text-to-speech/{voice}?output_format=mp3_44100_128", json.dumps({
                "text": text, "model_id": "eleven_v3", "voice_settings": {"stability": a.stability}}).encode()))
            note.write_text(text)
        wav = mp3.with_suffix(".wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-af", f"{TRIM},areverse,{TRIM},areverse,apad=pad_dur=0.06", "-ar", "24000", "-ac", "1", str(wav)], check=True)
        with wave.open(str(wav)) as w:
            sec = w.getnframes() / 24000
        need = sec / ((l["to"] - l["from"] - 1) / 30)
        hz, span, end = pitch(wav)
        return f"{i:02d}{a.set} {sec:.2f}s speed x{need:.2f}{' LONG' if need > 1.2 else ''} {hz:.0f}Hz range {span:.0f} end {end:+.0f} | {heard(wav)}"
    with ThreadPoolExecutor(4) as pool:
        for i, f in [(i, pool.submit(one, i)) for i in todo]:
            try:
                print(f.result(), flush=True)
            except RuntimeError as e:
                print(f"{i:02d} FAILED {e}")


def pick(a):
    out = Path("public/voice") / a.name
    out.mkdir(parents=True, exist_ok=True)
    for c in a.choice:
        i, s = c.split("=")
        shutil.copy(f"takes/{int(i):02d}{s}.wav", out / f"{int(i):02d}-raw.wav")
    n = len(json.loads(Path(a.reel).read_text())["lines"])
    print("still missing:", [i for i in range(n) if not (out / f"{i:02d}-raw.wav").exists()] or "none")


def music(a):
    new(a.out).write_bytes(call(key(), "/v1/music?output_format=mp3_44100_128", json.dumps({"prompt": a.prompt, "music_length_ms": a.seconds * 1000, "force_instrumental": True}).encode()))
    print("saved", a.out)


def mix(a):
    new(a.out)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.video], capture_output=True, text=True, check=True).stdout)
    subprocess.run(["ffmpeg", "-v", "error", "-i", a.video, "-i", a.bgm, "-filter_complex",
        f"[0:a]asplit[v][k];[1:a]loudnorm=I=-27:TP=-6,aresample=48000,apad,atrim=0:{d:.2f},afade=t=in:d=0.3,afade=t=out:st={d - 1.1:.2f}:d=1.1[m];"
        "[m][k]sidechaincompress=threshold=0.03:ratio=3:attack=30:release=350[b];[v][b]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", a.out], check=True)
    print("saved", a.out)


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
s = p.add_subparsers(dest="cmd", required=True)
c = s.add_parser("clone"); c.add_argument("sample"); c.add_argument("out"); c.add_argument("--name", required=True); c.add_argument("--consent", required=True); c.add_argument("--denoise", action="store_true", help="only when music or noise is in the sample")
c = s.add_parser("takes"); c.add_argument("reel"); c.add_argument("--voice-file", required=True); c.add_argument("--set", required=True); c.add_argument("--only"); c.add_argument("--stability", type=float, default=0, choices=[0, .5, 1])
c = s.add_parser("pick"); c.add_argument("reel"); c.add_argument("choice", nargs="+"); c.add_argument("--name", required=True)
c = s.add_parser("music"); c.add_argument("prompt"); c.add_argument("out"); c.add_argument("--seconds", type=int, default=30)
c = s.add_parser("mix"); c.add_argument("video"); c.add_argument("bgm"); c.add_argument("out")
if __name__ == "__main__":
    a = p.parse_args(); globals()[a.cmd](a)
