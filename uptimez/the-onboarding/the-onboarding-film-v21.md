# The Onboarding: the film as built, v21 (7 Dec 2026)

v21 replaces v19 (18 Nov) as the release. It was built after the v20 audit (lesson 283) with Tomas's picks only. v20 (commit `c7c673e`) was not approved. The script is still `the-onboarding-script-v11.md`, written before animation. This page is the film as built against it.

## What changed from v19, shot by shot

Each version was drawn in its own process and compared drawing by drawing. Every drawing not listed is byte-identical to v19. Timing, 76.83 s and 52 shots, is identical, so the mix and the lines did not move.

| Shot | v19 | v21 | Why |
|---|---|---|---|
| 1.3 | VISITOR showed as a sliver under the frame on his chest | VISITOR not drawn while the frame hangs on him | Badge rule: whole or not seen. The checker had been blind to this since v12 (lesson 283) |
| 1.5 | Pam carried the frame up to the nail, with two extra hands on its sides (four hands) | **1.5a** (drawings 0–5): she takes it off his chest by its sides, both arms whole. **1.5b** (6–17, camera `(104, 398, 2.4)`): after a cut the frame is already back on the nail, crooked. Pam stands on a step stool (`pm_ps.stool`, Pick a Side's) left of the plate. Her hands come down from out at her sides and she looks up at it. VISITOR is not drawn | Tomas: "draw her arms", "she rises on tiptoe", then "simplify". Three carries read as "the frame moves by itself" (v16; v19/v21 drafts; the stool carry, 2/2). The new hands row was found by a silhouette test first (below) |
| 3.1 | Ball hands on the plan's sides | Canon `clutch` at the plan's top corners (`board_two`), the Client at scale 0.72 | Tomas picked the canon over the v20 `edge` hand |
| 4.1, 5.1 | Don's fists on the ketchup stain (`pleased_low`) | Don's arms at his sides (`DON_HANDS`), with the faces as v19 | v20's `tug` covered DON (its v4 fault). The stain and DON both show |
| 5.1 | Pam's face neutral | A pressed mouth while the finger is up. The tablet stays all through | Tomas: B, the tablet stays. 6.1 opens on it |
| 6.1, 6.2, 9.1 | Sofía's hand a ball under the tablet, which hid her forearm | The canon `phone_grip` v4c (`hands_v4`): the palm behind, the tablet on it, the thumb up the near edge, three fingertips on the far bezel. "show" is lifted 8 units (`sofia_ob.GRIP_LIFT`) so the bigger palm clears his VISITOR | Tomas: "the phone hold is our canon" |
| 10.2 | The insert palm stopped short of the frame's edge | A white cuff and the green sleeve run out of the bottom edge | Canon close-ups: at the frame's edge, a hand and a short wrist stub |
| 2.2 | As v19 | As v19 | Tomas: keep v19. The bubble has no wall beside the antenna at this camera |
| Pam on the floor (8.5–10.5) | As v19 | As v19 | Tomas: keep v19. v20's upright kneel read as standing on short legs |

## Gates (all in `./build.sh ob`)

- `qa_ob.py` (v9): bubbles, tails, faces, badges. Clean. `KNOWN` is empty. The film module is loaded once (`once()`).
- `qa_ob_hands.py` (new, 7 Dec): one hand per wrist, and a hand that shows must show its forearm. It reads the finished picture against every rig arm. 922 drawings, 0 faults. Its plant, the pinned v19 1.5, must fail, and it does. Run through it, v19 fails in 1.5, 6.1, 6.2, 9.1 and 10.2.
- `qa_ob_speech.py`: 21 of 21 lines heard in the final mix.
- Format: 540 and native 1080, 30 fps, 2306 frames, BT.709. Loudness −14.0 LUFS, −1.4 dBTP on the AAC.
- The v19 pin (`ob_anim_v19.py`) still draws its 922 drawings md5-identical (`e1ce33ac…`). The cover `ob_cover_v1.png` is byte-identical.

## Tests with viewers

- Silhouettes of the hang (`DITreneris/uptimez` `the-blueprint/rough_work/pic_hands/hang_frame_silhouettes_v1.png`), 2/2. A low step with both arms up and palms under the plate read as "hanging a picture". Tiptoe on the floor read as the frame "balanced on her head". The stool with hands on the sides read as "carrying it".
- 1.5 as built, 2/2: "Pam hung it", nothing moves by itself, no hand without an arm, no face covered. The cut reads as a skipped moment, which is the simplification Tomas picked. Both viewers also said the frame on his chest in 1.3 looks unheld. That is v12's joke (it fell round his neck) and was left as approved.
- Not tested: whether it is funny, and the mix. Those need people with sound on.

## Protect list (as built)

1. **The first joke is physical and starts at 1.25 s:** the door slams and OUR FIRST CLIENT drops onto the Client (landing about 1.7 s), and a ficus leaf lands on his head. This is a frozen exception to "by 0:01": the film was approved on 18 Nov, before that rule (23 Nov).
2. He signs up wearing the frame and the leaf. Pam hangs it back, crooked.
3. "We'll take care of it." The plan goes into the shredder, with Don's eyes on Sofía.
4. The strips come out of the confetti cannon, and ONBOARDING COMPLETE is stamped.
5. The last shot is 10.5. It loops: he has lost the strip again and comes back to the door.

## Open

- Tag `uptimez-ob-v19` on `9ab928d`, and `uptimez-ob-v21` once this is merged. The session's push of tags was refused, so Tomas does it.
- The hands canon row "a frame onto a nail above the head" is `DITreneris/uptimez` PR #24.
