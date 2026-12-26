# Script, voice, captions, music

## Script

Write it as talk to a friend, one line per 2–5 s (a long scene holds several lines), then make the captions from it. `assets/example-reel.json` is a full example with voice directions: copy its shape, not its words.

| Part | Length | Example |
| --- | --- | --- |
| Question the viewer has | 2 s | シンク下、ごちゃごちゃになってない？ |
| Trouble (and, if there is room, a one-line promise) | 4 s | 奥の物は取れないし、重ねると、出すのも、大変！ |
| Product and how it is set up | 4 s | そんなときは、伸縮ラック！工具なしで、組み立て！ |
| 3–5 uses, then how it stores | 2–5 s each | 一段ふやせば、上の空間も、使える！ |
| End card | about 2.7 s | 気になる人は、楽天ルームをチェックしてね！ |

- About 7 spoken sounds per second (45センチ = よんじゅうごせんち = 9). Over 1.2x speed is `LONG`: cut words, do not speed up more.
- End a line on the key word: 「水切りもラク！」, 「出すのも、大変！」. Drawn-out ends (「ラクだよ〜」, 「大変で〜」) sound weak.
- Product facts only. An AI character has not bought or used the product, so no 「愛用」「買ってよかった」, and no effect the shop does not state.

## Voice (ElevenLabs)

Use the character's `voice.json`. To make one, `eleven.py clone sample.mp3 voice.json --name NAME --consent "..."`, **only when the speaker has agreed to voice learning and to advertising use.** Permission to use their video is not permission to learn their voice. Ask again for another character or purpose. With no consent, use a ready-made ElevenLabs voice (`{"voice_id": "..."}`) or Gemini.

Flat reading sounds like a machine. Write the directions in `read`; `say` stays plain:

| Want | Write in `read` |
| --- | --- |
| Feeling | a tag first: `[curious]` question, `[excited]` product, `[happy]` uses, `[frustrated]` trouble, `[impressed]` a number, `[cheerfully]` end |
| Rising end | `？`, or `〜？` / `〜！` on a question, a listed item or the last invitation; not on the key word |
| Stress on a word | a pause before it and `！` after it: `出すのも、大変！`, `使わないときは……パタンッ！と。` |
| Short end (key word) | stop at the word, no `〜` or particle after it |

`eleven_v3` with stability 0 gives the most feeling and varies each time, so record several takes (`eleven_multilingual_v2` misread Japanese):

```sh
python3 $S/scripts/eleven.py takes reel.json --voice-file voice.json --set a             # again with --set b, c
python3 $S/scripts/eleven.py takes reel.json --voice-file voice.json --set d --only 2,4  # new words need a new set
python3 $S/scripts/eleven.py pick reel.json --name MyVoice 0=a 1=c 2=d ...
python3 $S/scripts/voice.py reel.json --voice MyVoice                                    # places the lines, writes src/data.json
```

One set for a 30 s reel is about 300 characters of the plan. Music is charged to the same plan. Cloning and commercial use need a paid plan.

Choose by: what whisper heard matches the words; speed x1.15 or less; higher Hz and wider range (more lively); `end` above 0 where it should rise. Whisper also mishears correct speech (吸盤 → 9番, 厚さ → 暑さ): if all takes give the same wrong word, it is whisper. Tell the user which words to listen for.

When the user corrects one line, record only that line, keep the others, and render to a new file name. Change its caption to the same words.

Without ElevenLabs, `voice.py --voice Aoede` records with Gemini (`gemini-3.1-flash-tts-preview`). `gemini-3.8-flash-tts` read the style instruction aloud.

## Captions and end card

- One white line, about 16 characters, split where the voice pauses, never over the product. Keep the lower 20 % of the frame free (Instagram's buttons).
- Advertising must be recognisable: `#PR` is the **first** word of the post text. Add 「PR」 to the picture too unless the user declines.
- End card: 「楽天ROOMをチェックしてね」, 「プロフィールのリンクから」.

## Music

Instagram's popular songs are often not allowed in advertising. Ask where the music goes:

- In the video: `eleven.py music "Warm lo-fi pop instrumental ... no vocals" bgm.mp3`, then `eleven.py mix reel.mp4 bgm.mp3 out.mp4`. Offer two tracks.
- In the phone app: give the version without music. Voice 100 %, music 10–15 %, no lyrics, Meta Sound Collection.

## reel.json

Keep it in the Remotion folder. `from`/`to` are frames at 30 fps. Footage must be 720x1280. Put it, `icon.jpg` (the profile picture) and `end.jpg` (a still, shown blurred) in `public/`. `voice.py` reuses `public/voice/<name>/NN-raw.wav`.

Remotion is free for individuals and companies of up to 3 people; larger companies need a licence.
