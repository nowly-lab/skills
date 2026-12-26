# Kling footage

fal.ai queue, `kling/v4/video-to-video/edit`. About $0.094 per second, billed for input and output: seconds x 2 x 0.094. A 30 s reel is about $6, plus remakes. An unpaid account answers 403 "exhausted balance"; the person tops up at https://fal.ai/dashboard/billing.

## References

- `@Video1`: the original part without captions.
- Product: one image folded and one open (or its main states).
- Person: **crop to what the shot shows.** A full front-body picture makes Kling paste a standing person into hand-only shots.

| Shot | Person reference |
| --- | --- |
| Hands and arms only | sleeve and forearm crop |
| From behind, crouching, reaching up | back, waist up |
| Profile | side, waist up |

Add the face picture whenever a face can show. Give each replaced prop its own plain picture (no brands or known characters).

## Prompt, in this order

1. `Edit @Video1.`
2. What stays: the room, camera, hands and timing, and, **when the product is in the shot**, its exact shape, colours, mounts and movement.
3. The person: hair, clothes on both arms in every shot, posture, five fingers, at most two hands.
4. `Exactly ONE person. Show only the part of the body visible in @Video1, same place, size and pose. Never add a standing figure.`
5. Every item that changes, as `@ImageN = ...`.
6. One sentence per shot with its times: `Shot 1 (0.0-1.2 s): ...`
7. `Hard cuts only at the times given. No text, no captions, no logos.`

If **no person** is in a shot, leave out steps 3 and 4 and the person pictures, and write `No person, no hands.`

If the product is **not** in a shot (a "before" scene), leave its pictures out and write that the walls are bare. Otherwise Kling adds it.

## Check every part

Contact sheet at 2–3 frames per second: extra arms or people, sleeves of the original clothes left over, original toys left over, a second product, invented windows, changed framing. A bad hand-only shot can often be replaced by a good shot from another part at no cost.
