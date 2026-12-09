# Downloads Expedition v10: audit before the loop remake (9 Dec 2026)

Tomas: "gilus auditas, gili analizė, reikia perdaryti pagal kanoną, padaryti seamless loop animation."
Measured on `uptimez_DLX10_expedition_1080.mp4` with `tools/loop_gate.py`, `tools/motion_gate.py`, ffprobe, ebur128;
read against `docs/rules-loops.md`, `rules-motion.md`, `rules-lipsync.md`, `rules-sound.md`, `rules-covers.md`, the canon
in DITreneris/uptimez (`CANON.md`, `characters/`, `docs/rules-bubbles.md`, `docs/rules-hands-and-phones.md`).

## Measured

| What | Value | Rule | Verdict |
|---|---|---|---|
| File | 1080x1920, 30 fps, 654 frames, 21.8 s, BT.709 | | OK |
| Loudness | -15.4 LUFS, peak -1.9 dBFS | -14 to -16, peak under -1 | OK |
| Seam, picture | last frame vs frame 0: 64.8; the film's median step 0.04, p80 6.64 (9.8x) | the join no bigger than the film's busiest step | FAIL as seamless (it is a hard cut from the tower to the office) |
| Seam, subject | size x1.96 high, x1.46 wide, jumps 48 px of 266 | the eye's subject keeps its size and place | FAIL |
| Loop object | the tower spits FINAL (29); frame 0 has no page | the last frame is frame 0 with a NEW object | FAIL (the page never arrives) |
| Length | 654 frames, no bar grid; music 0-2.9 s and 10.9-13.4 s only | whole bars, music over the loop, tails wrap | FAIL |
| First joke | the cave is seen at 3.9 s; 0-3 s is Pam at her desk and a question | physical, by 0:01 | FAIL |
| Frame 0 | Pam alone, detail 48.9 against the film's 64.9 | frame 0 is the thumbnail | FAIL |
| Holds | 54 % of frames repeat the one before (PT loop v5: 31 %); one wide shot runs 13.5-19.9 s | | PARTIAL |
| Silence | none under -60 dB | | OK |

## Against the canon

| Part | In v10 | Canon now | Verdict |
|---|---|---|---|
| RUSH | the old kit column: white shirt to the floor, no trousers, belt or shoes | `rush_v3` (sheet v3) and the back sheet | FAIL |
| Pam | the old kit block | `pam_mf` v2 | FAIL |
| MAX | the old sheet | no sheet to the Don v4 standard yet | needs a sheet first |
| KEVIN | a sheet only in the film's folder | not in `characters/` | needs a sheet first |
| Room | a flat wall, a door, a desk with a monitor | the Blueprint office (`bp_set`, `pt_room`) | FAIL |
| DOWNLOADS door, hard hat, rope, hook | the film's own | not in the props registry | need rows |
| Hands and arms | kit mitts on straight sticks | `canon_hands`, `hands_lr`, TUCK | FAIL |
| Bubbles | Lilita 40, name cards with emoji (RUSH, PAM, KEVIN) | the series look: size 30, no name cards | FAIL |
| Lips | an open/shut flap | visemes from the voice (`rules-lipsync.md`) | FAIL |
| Motion | not built on twos with anticipation, hit-stop, settle | `rules-motion.md` | not measured frame by frame; built before the rules |
| Voices | `bf_emma`, `am_adam`, `am_michael`; an echo on "Hellooo?" | dry voices; no gag that needs the sound | PARTIAL |

## What the film does well (protect list)

1. The premise in one picture: the DOWNLOADS door opens on a cave.
2. KEVIN, the intern skeleton still holding FINAL (3).
3. The numbers escalate: FINAL (3), (27), (28), (29).
4. The beard: time passed in there.
5. "Downloads." as the answer to "Got the original?".

## What correlates

1. It was written as a 22 s sketch that runs once; the loop is a cut to the building at the end.
2. It was drawn with the old kit, before the character, room, hands and bubble canon.

## The remake

Not a polish of v10: a new film on the PT loop's method (bars of 56 frames, the canon room and figures, lips, motion,
gold-standard gates), keeping the protect list. Open decisions go through a grill before any board.
