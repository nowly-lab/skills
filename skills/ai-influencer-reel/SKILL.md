---
name: ai-influencer-reel
description: Use when making or changing photos, product reels, voice, captions or posts for an AI influencer (AIインフルエンサー, 商品紹介リール, 楽天ROOM アフィリエイト), when writing a reel script or directing its narration (台本, 読み上げ, 感情, BGM), when replacing the person in a reference video with Kling, or when designing a new AI character sheet.
---

# AI influencer reel

Each tool does one job: **Nano Banana 2 makes the person, Kling makes caption-free footage, ElevenLabs speaks, Remotion adds captions and the end card.** Words and timing can then change without paying for footage again.

Speak to the user in plain words in their language. Show pictures and videos (open them), one decision at a time. Make a new folder for each reel; never delete or overwrite earlier outputs.

**Character file.** A character needs a fixed look, voice, accounts and taste. Look for the project's own tips skill or notes for it first. If there is none, write one as you go: character sheet, reference pictures, `voice.json`, who gave which permission, accounts, and what the user rejected.

## Steps

1. **Permission and product.** Ask whether the reference video's owner allows a remade version for affiliate use, and get the video file. Without permission, do not remake it: write an own sequence of shots and use only the product. Read the product's facts (load limit, size, where it cannot be used) from the shop's own page.
2. **Person.** Use the character file, or make one: [character](references/character.md).
3. **Cut the reference** at its scene changes into 3–4 s parts (`footage.py`; Kling takes 3–30 s). Keep the scene frame numbers. Burned-in captions must be gone first: ask for the version without captions.
4. **Footage with Kling.** See [kling](references/kling.md). Say the price first, make about 6 s, look at it, then make the rest.
5. **Compare with the reference** side by side, scene by scene: product shape, extra objects, number of people, framing, sleeves. Remake only the scenes that differ.
6. **Join the parts** at the original scene lengths into one caption-free MP4 (`footage.py join`; 30 fps, 720x1280).
7. **Script, voice, captions, end card, music.** Start here when the footage is already finished. Show the script first, then the voice. See [script and voice](references/voice-captions.md).
8. **Cover.** Always make one, before posting: without it the profile grid shows a random frame and nobody can tell what the product is. See [cover](references/cover.md).
9. **Check and show.** Read a contact sheet of the finished file, then open the video and the cover. You cannot hear it: say so and ask the user to listen for tone and misreadings.
10. **Post** only after the user has seen the video, the cover and the exact text. See [posting](references/posting.md).

## What looks fake or cheap

| Seen | Do this |
| --- | --- |
| Big head, low hips, thick thighs | Full-body reference, 7.5–8 heads tall, photographed from at least 3 m, never from above |
| Hunched back, or a stiff upright pose | Straight but relaxed back, caught in the middle of a movement |
| Blurred background, front-facing portrait as profile picture | Everything sharp, wide shot, side profile, ordinary phone look |
| Bright colours, acted poses, colourful clutter | Muted colours, quiet, few objects (a short "before" scene may be untidy) |
| Boxed captions in the middle | Spoken words, one small white line, low, never over the product |
| Flat voice, drawn-out ends (「ラクだよ〜」「大変で〜」) | Feeling, stressed key words, lines that end on the key word |

## Scripts

```sh
S=~/.agents/skills/ai-influencer-reel
python3 $S/scripts/footage.py scenes original.mp4             # then: cut, join (see the file's header)
python3 $S/scripts/kling_edit.py jobs.json --cap 7            # prints the price only
python3 $S/scripts/kling_edit.py jobs.json --cap 7 --run      # pays; ledger.jsonl keeps the total
cp -R $S/assets/remotion my-reel && cd my-reel && mkdir public && npm install --ignore-scripts   # reel.json goes here
python3 $S/scripts/eleven.py --help                           # voice takes, pick; clone, music, mix
python3 $S/scripts/voice.py reel.json --voice MyVoice         # places the picked takes, writes src/data.json
python3 $S/scripts/cover.py public/footage.mp4 13.3 cover-1.jpg --small "工具なしで組み立て" --big 'シンク下の\n伸縮ラック'   # also writes cover-1-grid.jpg
REMOTION_DISABLE_TELEMETRY=1 npx remotion render src/index.ts Reel out-1.mp4 --crf=17   # a new name each time: it overwrites
ffmpeg -v error -i out-1.mp4 -vf "fps=1,scale=180:-1,tile=6x6" -frames:v 1 sheet-1.png   # contact sheet, one picture per second
```

Needs Python 3, Node and `ffmpeg`; `whisper-cli` is optional (`WHISPER_MODEL` = path of a ggml model). Keys come from the environment: `FAL_KEY`, `ELEVENLABS_API_KEY`, `GEMINI_API_KEY`. Pass them from a password manager for the one command; never print or save them. Top-ups, passwords and verification codes are the user's.
