# Comfort Zone (Hoodyz) — V9 in work (12 Dec), v1–v8 frozen

## V9 (12 Dec): a clean rebuild on one master scene — gates G1–G4 drawn, not yet animated

Tomas's picks (12 Dec): the ending is Eva's photo that becomes frame 0 (no TV, no room); the lightning knocks the medal down and it rolls
along the floor into the zone to the robot; one new clean file with a master scene and gates, stills to him after each gate; at the medal
moment Eva turns her phone to the robot and at the very end back to Hoody, who snaps into the hero pose; the robot is naive and delighted,
never smug; the robot sits in pose A2 (A's hanging legs, a hand on the cat, the plaid as cloth).

| File | What it is | Sheets it writes |
|---|---|---|
| `scene_v9.py` | The master set: one coordinate system, the prop registry (anchor, parent, z, states), the cast's marks | `cz9_g1_set.png`, `cz9_g1_marks.png` (`python3 scene_v9.py g1`, exits 1 if a text box leaves the safe zone) |
| `stage_v9.py` | The cast on their marks, the seated robot (A2), `frame()` draws any state of the scene | `cz9_g2_*.png` (`python3 stage_v9.py g2`) |
| `sit_v9.py` | Pose sheets for the seated robot | `cz9_sit_sheet.png`, `cz9_sit_a2.png` |
| `g3_v9.py` | The object tests: 20 key stills (slippers 1–5, the seat 6–9, the medal's fall 10–15, the pick-up and the end 16–20) | `cz9_g3_*.png` |
| `cam_v9.py` | The camera test: 14 shots, four cameras (WIDE, TWO, SOFA, ZONE), each a window on the master scene; measured checks | `cz9_g4_shots.png`, `cz9_g4_cameras.png` (exits 1 on a fault) |

v1–v8 are not imported by V9. `cast_cz2.py` got one opt-in hook (`EVA_PH`, empty by default) for Eva's phone pose towards the robot;
v1–v8 were not re-rendered to compare.

**Open after the G4 audit (outside, 8/10, "GO with polish"), waiting for Tomas:** may the floor label drop below y 1600 or be cropped in the
TWO and SOFA shots (it frees the title bar from his hair); the medal 12 % bigger everywhere; Eva leaning over the sofa back to film the robot
in shot 13. Known notes in TWO: the label cropped to "ZONE", his hair behind the title pill, the cat cut by the frame edge in shot 2.
Not done yet: G5 (loop test), animation, sound. No cold test was run on the G3 v2 and G4 sheets.

## v1–v8: FROZEN (30 Nov)

**Status: development frozen by Tomas on 30 Nov after the V8 audit (FAIL).** Nothing here is a master. Do not render, patch or extend v8. The next step is the V9 plan below, and only on Tomas's go.

## Premise

Hoody preaches "Leave your comfort zone!" and steps out of it for Eva's phone camera. The naive robot takes his place: his slippers, the sofa, the cat, Eva's attention. Then the gold medal goes to the robot too. At the end Eva photographs him again, and he snaps straight back into the hero pose. His staged photo becomes the motivational picture, and the film loops.

## Where it stopped

| Version | File | What it is | Result |
|---|---|---|---|
| keys v1–v3, frame 0 v1–v3 | `keys_v1.py`, `keys_v2.py`, `world_v1-3.py` | Board, frame 0 close-up | Cold v1 3/5, v2 4/5 |
| animatic v1–v3 | `animatic_v1.py`, `animatic_v2.py`, `animatic_v3.py` | 11.3 s, the last real drawing code | v2 3/5, v3 4/5 (the motive read once Eva's phone insert came in) |
| v4–v5 | `animatic_v4.py`, `animatic_v5.py` | v3 retimed to 15.4–15.5 s, one-flight medal, phone over her shoulder | v4 5/5 (3 viewers) |
| v6–v7 | `animatic_v6.py`, `animatic_v7.py`, `tv_v1.py`, `tv_v2.py` | TV prologue + rewind, step fix, two medals | v7 5/5 (3 viewers), rewind too fast, "two medals?" |
| **v8** | `animatic_v8.py`, `tv_v3-v5.py`, `world_v6.py` | Structure C: pose + title opener, one gold medal, HIS → ITS MEDAL, the end pulls back to a portrait TV in the room, the remote restarts the video | **Outside audit: FAIL** |

Silent renders (`cz_animatic_v2…v8_silent.mp4`) are local only (not committed, like the other episodes). Rebuild any version with `python3 /tmp/render.py`-style piping of `draw(n)` into ffmpeg, or regenerate the strips: `python3 animatic_vN.py strips`.

Gates that passed on v8: loop seam 0/255 (`safe_v8.py`), safe zone, 480 frames. These did not catch what failed.

## Why v8 failed (the V8 audit, Tomas: "blogai, labai blogai")

1. **No master scene.** v4–v8 are not drawings. Each one imports the one before and overwrites parts of `animatic_v3.py` at import (`exec` of edited source). Every prop has its own hand-placed coordinates per shot: the medal path is keyed by hand, the cat, the plaid and the slippers are placed per beat, the TV is a screen-space overlay. Nothing has an anchor, a parent, a scale or a contact shadow.
2. **The medal flight never worked.** It was retimed and rerouted six times (v2–v8). Every cold test called it too fast, a "teleport" or unclear. The rule is "same misread three times → change the gesture". It was not applied.
3. **Props drawn as stickers:** Eva's fingertips are three rounded rectangles, the remote is a black bar, and the end's TV appears from nowhere where the lamp stands. The medal is too big, and a white flash fills 4 full frames.
4. **Structure churn.** In one day the opener changed four times (close-up → TV + rewind → TV + room → structure C) while repairs were stacked on top. Tomas said "too fast, I can't follow" and the pace didn't change. The series rule of two polish rounds was long exceeded.

## Tomas's locked picks (the protect list)

- The motto "Leave your comfort zone!" (his C voice) and "…magic." (human).
- He steps out of his slippers at the line; the robot wears them.
- The sofa world is a warm island in a dark void (no sunrise); the cloud, then wind, then rain.
- The motive: Eva's phone (over her shoulder, REC). He poses for it; at the end he snaps back into the hero face for it.
- ONE medal (gold "1"); the bar switch HIS MEDAL → ITS MEDAL when the robot gets it.
- Structure C (30 Nov): a clean opener (his pose + the title), the story in order, the room revealed at the end.
- The cat enjoys Hoody's company at the start, the robot's at the end.

## Open decisions (asked 30 Nov, not yet answered)

1. **How the medal reaches the robot.** (a) recommended: Eva takes it off the hook and hangs it on the robot (the audit's proposal; he loses the medal and her attention). (b) The lightning drops it and the robot picks it up. (c) Keep the flight (not recommended).
2. **Code.** (a) recommended: one new clean file with a master scene, every prop with anchor / parent / scale / z / contact / state / shadow. The camera moves only through the scene. v1–v8 stay untouched.
3. **Order: the V9 gates.** G1 static scene, no people. G2 contact sheet: the robot in the chair, the cat on its knees, the cup on the armrest, the medal on its chest, the phone in a whole hand. G3 object tests: the medal transfer, raising the phone. G4 camera test, props still. G5 loop test: positions, scale, prop states, bar label. Stills to Tomas after each gate; no full render before all five pass.
4. **The TV.** (a) recommended: it stands in the room from the first wide shot, in its own place (not where the lamp is). (b) Drop the TV and go back to the photo-card loop.
5. **Pace.** One step at a time, the next only after Tomas's "ok"; no story changes during the repair.

## Files

- World: `world_v1.py` … `world_v6.py` (v6: one gold medal, `medal_on`).
- Cast: `cast_cz.py`, `cast_cz2.py` (adds the `free` arm target used for in-betweens).
- Keys: `keys_v1.py`, `keys_v2.py`.
- Animatics: `animatic_v1.py` … `animatic_v8.py`.
- TV room stills: `tv_v1.py` … `tv_v5.py`.
- Gates: `safe_v2.py` … `safe_v8.py` (safe zone + loop seam per version).
- Strips and stills: `cz_*.png`.

Lesson: [`docs/lessons.md`](../../docs/lessons.md) No. 272.
