# MMR v6: Hoody's hands (and the new shots' hands) painted by Gemini, through Claude in Chrome

Tomas 21 Dec: "prisijunk per mcp prie claude chrome ir susigeneruok per gemini rankas hoody ir scenas kurių reikia
abiem filmam, plan detailed process". This is that process, built on the series' own Gemini-hands pipeline
(DITreneris/uptimez `docs/rules-hands-and-phones.md` rows of 15-20 Dec, `docs/cast-pose-library-v1.md`; animator
`uptimez/src/rv_gemini_work.py`, `rv_gemini_hands.py`, `ctm_big_hands.py`). Nothing new is invented where that exists.

## The rules it follows (from the canon and Tomas's standing notes)

1. **Gemini never gets a figure without hands**: it gets the shot's own work frame with the rig's arms and coded hands
   drawn as the guide, plus (from step 2 on) a sheet of hand examples from Hoody's own library (Tomas 20 Dec).
2. **One paint per POSE, not per shot** (rules row of 19-20 Dec): a cut-out holds for the pose it was painted on.
3. **The prompt is self-contained**: it names the one uploaded file and describes everything in words; never "the first
   image" (Tomas 6 Dec). It says the arms do not move (a prompt that let Gemini move an arm put the hand where the rig
   cannot reach: E16 D-52 try 1).
4. **The cut is taken only where the paint changed**, against the same frame drawn without the coded hands
   (`rv_gemini_work.cut`: `hull` per hand, `body_only` = skin, sleeve and the ink round them), **looked at at 4x
   before it is shown**. **One prop, one hold**: a hand on a prop (the pig, the cup) is cut WITH the prop's pixels it
   touches.
5. **Pasted in the rig's own coordinates**, the coded hands off first (`ctm_big_hands.no_hands`); in a moving shot the
   cut-out rides the wrist (position and forearm angle per frame).
6. **At most 2 files per upload** (Tomas 20 Dec, Runway; kept for Gemini too), each upload at most 3.8 MB (the Chrome
   tool's limit): work frames go up as high-quality JPEG if the PNG is bigger.
7. **Stills before any render**; two failed tries at one pose: stop and show options with pictures.
8. **Frame 0 is the seam of both loops**: a pasted hand there must be identical on frame 0 and on the last frame of
   each part, and G5 is re-run.

## The mechanics in Chrome

- Tab: a new tab in Tomas's Chrome (the extension is connected: checked 21 Dec), gemini.google.com, his own sign-in.
- Up: `file_upload` on Gemini's file input, from `/home/claude/...` (the session's folder), 1-2 files a message.
- Down: Gemini's own download button saves the image to his Downloads; Claude reads it from there through the desktop
  app (read-only access to the Downloads folder, asked once), copies it into the repo folder, and works on the copy.
- Every prompt is also saved next to its work frame (`<id>_prompt.txt`), as E16 did, so a paint can be redone.

## Step 1: Hoody's hand library (the D sheet)

The series' D sheet, 16 arm poses on Hoody's own rig (`sheet_cast.py hoody`, his navy hoodie cuffs, his skin), painted by
Gemini with the shared edit prompt + Hoody's look. It becomes the "hand examples" sheet for every later paint, and it is
the nearest thing to a cut-out for poses that repeat. Output: `pic_hands/hoody_gemini/library_v1/`.
Tomas looks at it cell by cell (ok / fail) before step 2.

## Step 2: the poses in both films (one paint each)

| Id | Pose (Hoody) | Shots (part 1 / part 2) | Moves? |
|---|---|---|---|
| H1 | Seated, hugging the pig on the desk: the near hand grips its top, the far palm on its side | P1: 1, 2b / P2: R | yes: with the pig (wrist-anchored) |
| H2 | Standing, one palm raised for the high five, the other hand by his side | P1: 3 | small (the leap) |
| H3 | INSERT: his raised palm, empty, slowly turning over into a begging hand | P1: 4 (the match cut's first half) | yes: 2 paints (up, turned) |
| H4 | Seated on the steps, the paper cup held in both hands on his knees | P1: 5 / P2: 6, 11, 13, 14 | small |
| H4m | The begging hand holding the cup, the match cut's second half (same screen place as H3's turned hand) | P1: 5 | no |
| H5 | Standing up on the steps, the cup in one hand, the other hand hanging | P1: 6 / P2: 6 | small |
| H6 | The cup held up in both hands toward the robot | P2: 8 | small |
| H7 | DROPPED 21 Dec (Tomas B): the cup turned over above his open palm | P2: 9 | g0 fitted the rig, but the coded arms broke the elbows; shot 9 = v5 |

Each pose: the first shot's frame drawn as on the board, pushed in on Hoody (2x, 1080x1920), the coded hands as the guide:
`v6/gemini_hands/<id>_work.png` + `<id>_prompt.txt`; Tomas's ok on the paint; the cut at 4x; pasted; the stills of every
shot of that pose at full size and 270 px; then "tinka".

## Step 3: the new shots' scenes

The new scenes stay drawn in code (the set, the cast, the camera are the film's); Gemini paints only their hands, on the
shot's own work frame (rule 1). New shots and their poses: P1 2b (H1), P1 4 -> 5 match cut (H3, H4m), P1 6 the robot's
wave (the robot's pincer is the film's, not repainted), P1 7 MY AI's phone (Eva's hands, see the question below),
P2 9 the cup flip (H7), P2 14 the point at itself (the robot's; not repainted).

## Order and checkpoints

1. D sheet (16 cells) -> Tomas: cell by cell.
2. H1 (it carries frame 0) -> cut -> frame 0, 2b and shot 1 stills -> G5 -> Tomas.
3. H4 (the most shots) -> stills in P2 6, 11, 13, 14 -> Tomas.
4. H2, H3, H4m, H5, H6, H7, one at a time, each with its stills.
5. Board stills of both parts with every Gemini hand in -> then the 540 renders.

## Open (Tomas decides before step 1)

- **Eva and the two casino women**: their hands are the series mitten. With Hoody's hands painted, they will look
  different side by side (P1 6-7, P2 11, 13, 14). Paint theirs too (more poses), or Hoody only?
- **The look of Hoody's hands**: Gemini paints fingers; the Hoodyz series so far uses the mitten. The D sheet will show
  what Gemini gives on his rig; the prompt can ask for simple cartoon hands with four fingers to stay in the series' style.

## Status 21 Dec, 10:30

| Step | State |
|---|---|
| 1 D sheet (16, on rig) | done: `library_v1/hoody_sheet_D_gemini.jpg` (Tomas's download, 2048) |
| 1b P sheet, props in the hands (16, on rig, pushed in) | canon v1.1: `library_v1/hoody_sheet_P_canon.jpg` (best cell of runs r1/r2; 12 and 13 re-painted alone, screen grabs) |
| G1, G2 gesture sheets (Tomas, free, NOT on rig) | reference only: prompts and new rig poses |
| E sheet (pig, coin, bill, reactions on rig) | Gemini preview only (1024 screen grab), not in the library; P covers its prop cells |
| Library | 64 poses, `library_v1/poses/`, `index.json` (`on_rig`), `slice_library.py` |
| 2 per-pose paints H1..H7 | H1 in: `gemini_hands/h1.py` (cut + anchor), g2.HUG_HAND opt-in, shot2b.H1 on; frame 0 = approved still (mean 0.05), deterministic; 2b turns with the pig: `h1_rot.py`, 16 Gemini cuts F0..F30 (angle -74..-84 deg, steps <= 4 deg); H4 in: `h4.py` (two cuts, g2.STEPS_HANDS opt-in, the cup stays the rig's), shot 5 keys checked; shots 13, 14, P2 6-seated, 11 to wire when the part masters exist; H2 in: `h2.py` (cut drawn in place via g2.STEPS_HANDS callable, so MY AI's hand stays in front), shot 3 F0-59 checked; H5 not needed (shot 6: the car covers his standing hands); H6 in: `h6.py` + shared `gcut.py` (H6a other-down + cup, H6b other-out from F60), g2.STEPS_DEV opt-in (device px wrists); H3 in: `h3.py` (one Gemini palm H3b for 4 F14-29 and under the cup in 5 F0-10; H2 for 4 F0-13; H4 fingers turned with the forearm while the cup comes down, `h4.FINGERS`/`ROTATE` opt-ins), shots 4->5 built (`part1/shot4_5.py`, B); H3a paint not used; H7 dropped (Tomas B, 21 Dec): shot 9 = v5 in 33 frames (`part2/shot9.py`, FLIP off; `h7.py` and g3 OVR cup_hide kept, opt-in) |
