---
name: quality-assurance-agent
description: Detailed drawing audit for scene stills. Measures who is inside the camera, then looks at the frame.
---

# Drawing audit

The hub QA skill checks a pull request. This skill checks a drawing. A still that looks fine at thumbnail size is not a pass. Measure first, then open the picture at full size.

## 1. Name the frame

| Picture | Logical frame | Checker | Set |
|---|---|---|---|
| UptimeZ 9:16 | 540×960, rendered 1080×1920 | `uptimez/src/uz_check.py` | `uptimez/series/front-desk-set.md`, `src/fs_set4.py` |
| Blueprint 16:9 | 960×540, centre (480, 270), rendered 1920×1080 | `uptimez/src/bp_draw_audit.py` | `uptimez/the-blueprint/set-16x9.md` |
| Hoodyz | 1080×1920 | `hoodyz/qa.py` plus the episode gates skill | `hoodyz/CLAUDE.md` |

`kit.W, kit.H` stay 540×960 even while a 16:9 still is drawn. `uz_check.py` reads that size. It is the wrong checker for `bp_frame.py`.

GV face bands (CU r ≥ 120 at 540 px) are the 9:16 bands. S0 at zoom 1.0 is a wide of a 960-wide room, so a face reads smaller. Do not fail it on the 540 bands.

## 2. Read before looking

1. The set source of truth for that frame.
2. For a tail or a bubble: `docs/rules-bubbles.md`, the place table. Name the place. Do not grep `docs/lessons.md` for a tail shape. For a sign, a mouth, or scale: `docs/lessons.md`. For a hand, an arm, a held prop, or a phone: `docs/rules-hands-and-phones.md`, the job table. Do not grep `docs/lessons.md` for a hand shape. For a leg, a walk, a knee, or a shoe: `docs/rules-legs.md`, the job table. Do not grep `docs/lessons.md` for a stride.
3. This skill's `lessons.md`.
4. The scene file's shot row: camera name, line, motion.

If the set file and the scene file disagree, the set file wins for where things stand. The scene file wins for which shot is which. Report the disagreement. Do not edit the set to match the scene.

## 3. Measure the camera

`bp_frame.view` is: translate to the frame centre, scale by zoom, translate by minus the camera point.

Visible world of `(cx, cy, z)` on a `W×H` frame:

- `x` from `cx - (W/2)/z` to `cx + (W/2)/z`
- `y` from `cy - (H/2)/z` to `cy + (H/2)/z`

A head is in frame only when both numbers land inside that rect. Feet below the frame are a crop. A head past the side is a miss.

On 16:9, from `uptimez/src`:

```
python bp_draw_audit.py
```

The interpreter on the build machine is the one named in `set-16x9.md`. Exit 1 is a fail. Do not weaken a row so the script exits 0.

Live cameras are in the scene file. Shot 05 is NIGHT. Shot 11 is PUSH. `--plant` puts back the 25 Nov misses and must exit 1:

- Shot 05 was `SHRED`. Pam's head is outside that camera.
- Shot 11 was `COUNTER`. The Client and both pocket points are outside it.
- The old shred sheet, the finger, and the stamp page sit below y 540. The floor line is y 400.

`frame_fall` is the motion mark that does land inside S0. A check that fails that one is wrong.

### A hand is not cleared by the arm count

`bp_draw_audit.py --hands` exits 0 when the boxes in `bp_picture.py` overlap. Those boxes are built by the same function that draws the sleeve. A rubber tube, a second `point` on the rig's own hand, and a phone rectangle all pass it. `--hands --plant` only drops the hand and then the arm. It does not plant a second hand.

On a 16:9 hand or phone, run `bp_draw_audit.py --grips`, then `--grips --plant`. Live exits 0 on the grip stills. Plant exits 1 when a sleeve stroke, a second `point`, and a phone rectangle are caught. `--hands` stays in the report as the old box check. It is not the hand result.

`uz_check.py` fails a character with more than two declared arms. A stroke that was never declared, a second shape on the same wrist, and a phone drawn as a rectangle are not that check. On 9:16 the hand result is the PNG against the job table, not a clean `LIMBS` line.

A cold viewer who says what the prop does ("he shreds the page") has answered the story. The hand passes when the still shows the job's shape on the hand the pose returns. Three viewers naming the action do not clear a bad hand.

### A walk is not cleared by the surface just drawn

`bp_picture.py walk` used to measure the lifted sole on a surface it had just drawn, then leave `bp_walk_back_mid.png` on disk. That file is the v6 fail: both boots on the beige, gap 19, md5 `4f4dca3a`. The lift is `bp_walk_back_pass.png`, gap 47.

On a Blueprint step back, run `python bp_picture.py walk`, then `walk --plant`. Live exits 0 when the pass still's gap matches the surface. Plant exits 1 because 19 and 47 disagree. A green walk does not pass the mid file. The pass is that PNG against `docs/rules-legs.md`, and the stance foot at 0 px of slide.

### A bubble is not cleared by the gate

`speech_gate.check` measures a circle. A tip on the cheek outline passes when it is below the hair line and outside the mouth disc, so an earring, glasses, a headset, or a curl on that outline can pass. A named card with no tail returns before the hair above the circle is seen. The gate does not read the painted size. `speech.draw` lowers that size toward 15 when the wall is short.

On a bubble, open the PNG and the joint crop. The pass is `docs/rules-bubbles.md`. A clear `speech_gate` is not that pass until a plant exits 1 on the earring, the card on another head, and a size under 26. Those plants are not written yet. `bp_canon_sheet_v1.png` is the picture of the places. Its side tip is on cheek skin and the earring hangs below the tail. `bp_canon_check.py` refuses a tail or a box on the earring, a person line that does not fit at size 26, and a card that is not wall.

## 4. Look at the still

Open the PNG at full size. Crop the detail the change touches. Six frames when the shot moves. A passing script is not a reason to skip this.

On every frame, in this order:

| Check | Fail |
|---|---|
| Speaker | The person who says the line, and the person they say it to, have a head inside the camera |
| Cast across a cut | Someone in the outgoing frame is gone in the next frame with no exit |
| Signs | A word is cut by the frame. Whole in, or whole out. The locked exception is written in `set-16x9.md`: COUNTER crops the top of OUR FIRST CLIENT |
| Type in its plate | A second line falls out of the nameplate, the door plate, or the bin window |
| Props | Paper outside the shredder window, the mug off the desk top, a label off its holder |
| Shadows | Contact shadows disagree about direction. On this 16:9 room they go down and to the right |
| Scale | UptimeZ: Don is the tallest person in a frame he shares. Hoodyz: Hoody and Eva match, MY AI is 0.6 of them. Distance scales a whole plane together |
| Limbs | More than two arms. A held prop whose hand cannot reach it. This row is the count. It is not the hand, and it is not the leg |
| Leg | A planted shoe that moves. A side view with two hips. A sheared quad on a new shot (`sofia_ss.LEGS` left on). The job is not the row in `docs/rules-legs.md`. The stance foot is not at 0 px of slide. A leg-coloured chord across the front gap below the seam. An old shoe left on the floor outside the new footprints. Paper below the seam is the two legs. The kept mid still is treated as the lift |
| Hand | The shape is not the job in `docs/rules-hands-and-phones.md`. A second hand on the wrist. A sleeve of one width. A phone that is not `phone_grip`. The thumb on the word. The word unread at 270 px wide. An elbow under about 20° that does not hang, or a fold over about 140° |
| Tail | A tail on hair, a crown, an eye, the mouth, or a prop on the cheek (an earring, glasses, a headset, a curl). New UptimeZ tails are 10–20 px past the box, tip on skin. The place is not named |
| Text | 9:16 bubbles inside `speech_gate.SAFE` `(18, 96, 522, 820)`. 16:9 bubbles inside `SAFE_16X9` `(24, 24, 936, 516)`. A bubble covers a face. A named card covers another head, including hair outside the face circle. Painted size under 26, or more than 3 rows |
| Old room | A 16:9 overlay still uses the 9:16 floor (world y around 800). This room's floor is y 400 |
| Lock | A new poster, plant, or moved door, desk, or person, done so the shot would frame |
| Loop | Blueprint 16:9 is not a loop. The pass is `check_film(..., format="16x9", loop_max=None)`. A last frame that is not frame 0 is correct there. Where `check_film` runs on a 9:16 file, it fails `LOOP` when the mean pixel difference between frame 0 and the last frame is above 3/255, and only when both frames decode. It compares pixels only. *The Offer* does not call it. `of_cut.slap_ok` requires the last frame to be Father's palm on the bonnet, and frame 0's fist is the next blow. A two-frame hold has no plant yet. Do not close it from a research document, a score, or a BUILD mark |

Hoodyz adds the gates in `hoodyz/.claude/skills/animation-episode-gates/SKILL.md`: full size at 432 px or wider, prop timeline, dead zones x 60–960 and y 210–1600 at 1080×1920. Those numbers are not the UptimeZ numbers.

## 5. Report

One table. A row needs a file, a shot id, and a number.

| Check | Result | Evidence |
|---|---|---|
| Shot 05 Pam | fail | head world (694, 338) on SHRED, visible x ends 631, screen x 1051 |

Result is `ok`, `partial`, `fail`, or `disagree`.

Under the table, two or three causes that explain more than one row. Then say which rows would undo a lock Tomas already made. Do not move the set. The next still, when the geometry is the fault, is a camera or a mark coordinate, measured again before it is written into `set-16x9.md`.

## References

- Agent: `.cursor/agents/quality-assurance-agent.md`
- Hub original (do not run it on these drawings): `C:\059_home_page\.cursor\skills\quality-assurance-agent\SKILL.md`
- Process: `uptimez/series/production-process.md` rule 2. A check counts after it has caught a known failure
