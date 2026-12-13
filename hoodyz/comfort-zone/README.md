# Comfort Zone (Hoodyz) — V9 animated with sound (12 Dec), v1–v8 frozen

## V9 status (12 Dec, evening): animated, with sound — `cz9_v9.mp4` (18 s, 1080×1920, 30 fps, 540 frames). Tomas: "tinka".

Build: `python3 motion_v9.py` (picture, silent `cz9_motion.mp4`) then `python3 sound_v9.py` (mix, `cz9_v9.mp4`, `lines_v9.json`);
QA: `ASR_DIR=… python3 ../qa.py comfort-zone/cz9_v9.mp4 540 comfort-zone/lines_v9.json` (GATE PASS: −15.1 LUFS, −4.2 dBTP, both lines 100 %, also at ±0.1 s and ±1 dB); loop seam 0/255.

| File | What |
|---|---|
| `timing_v9.py` | the one source of frames: 120 BPM, 9 bars; shots, lines, sfx, label switch (ITS at 436) |
| `walk_v9.py`, `robot_v9.py`, `medal_v9.py`, `pickup_v9.py`, `phone_v9.py` | the five motion tests Tomas approved one by one (leap, slippers and seat, medal physics, pickup, phone swing); each still renders its own test clip |
| `motion_v9.py` | the film: the tests on their frames, the in-betweens, secondary motion, polish rounds 1 and 2, the label pop |
| `sound_v9.py` | synthesised warm music (bed A; `MUSIC=B` is a rejected "motivational" try), Tomas's voice (motto: rec70 with "your" 30 % shorter; magic: rec73), his rain/thunder recordings, synthesised sfx |
| `props_slippers_v9.py` | prop sheet HIS SLIPPERS (Tomas picked B, white bunny slippers; one design and size everywhere, `scene_v9.bunny`) |

Decisions closed by Tomas on 12 Dec (protect list): the payoff card at both ends; hard cuts between cameras, shake only on the thunder; Hoody leaves by a leap; the medal's drop continues across the cut to the ZONE camera; the FEET shot for the slippers; the robot hops back onto the seat before the selfie; bunny slippers; music bed A; two polish rounds, both used.

Lessons from this build:
- A prop that carries a transfer needs contrast and a silhouette on the set it lies on: peach slippers on an orange rug were missed by four cold reads; the white bunny pair read at once and one viewer traced the whole transfer unprompted.
- A cause nobody reads silent (nine reads missed a 50 px bolt) needs a shape, a duration and a trace: a long forked bolt, 10 frames, a burnt corner that stays. Then 2/2 read it.
- The same misread three times: change the gesture (walk → leap; hop off the sofa → slip off its edge), not its timing.
- A rumble under a one-word line changes what ASR hears ("magic" → "Imagine"): end the tail before the line, test the line at ±0.1 s.
- Scaling the whole title pill for the label pop ran it off the frame; the series' capsule pop (every-failure `capsule_pop`) keeps the bar still.

Left open (seen by cold viewers, not polish): the robot stands up from the seat across a cut; in the wide shot Hoody's dark sleeve melts into the night; Eva's body barely moves.

## V9 (12 Dec): a clean rebuild on one master scene — gates G1–G5 drawn and measured, not yet animated

Tomas's picks (12 Dec):
- The ending is Eva's photo that becomes frame 0 (no TV, no room). The card carries his caption LEAVE YOUR COMFORT ZONE! on its bottom edge; the title bar turns back to HIS MEDAL only when the card has landed.
- The lightning hits the sign, the hook flings the medal into the zone, it rolls along the floor to the robot.
- One master scene with gates, stills to him after each gate.
- Eva holds the phone in ONE hand (the free fist on her hip). At the medal moment she takes a **selfie with the robot** (it waves at the phone, the flash fires, the bar turns to ITS MEDAL); at the very end the phone goes back to Hoody, who poses with a forced smile.
- The robot is naive and delighted, never smug. It sits in pose A2 (A's hanging legs, a hand on the cat, the plaid as cloth).
- G4 polish (one round, closed): the floor label is free in the two close cameras; the medal 12 % bigger everywhere; Hoody's faces run pride > optimism > doubt > hope > shock > let down > forced smile; contact shadows under the cat and the robot's legs; drips off his cuffs and hem; a quieter arrow and a tighter lamp pool. His wrists and cuffs are left for the hands canon (a shared rig).

| File | What it is | Sheets it writes |
|---|---|---|
| `scene_v9.py` | The master set: one coordinate system, the prop registry (anchor, parent, z, states), the cast's marks | `cz9_g1_set.png`, `cz9_g1_marks.png` (`python3 scene_v9.py g1`, exits 1 if a text box leaves the safe zone) |
| `stage_v9.py` | The cast on their marks, Eva's two poses (`him`, `selfie`) and her flash, the seated robot (A2), `frame()` draws any state | `cz9_g2_*.png` (`python3 stage_v9.py g2`) |
| `sit_v9.py`, `eva_v9.py` | Pose sheets: the seated robot; Eva's phone poses with their silhouette tests (`eva_test*/`) | `cz9_sit_*.png`, `cz9_eva_*.png` |
| `g3_v9.py` | The object tests: 20 key stills (slippers 1–5, the seat 6–9, the medal's fall 10–15, the pick-up and the end 16–20) | `cz9_g3_*.png` |
| `cam_v9.py` | The camera test: 14 shots, four cameras (WIDE, TWO, SOFA, ZONE), each a window on the master scene; measured checks | `cz9_g4_shots.png`, `cz9_g4_cameras.png` (exits 1 on a fault) |
| `loop_v9.py` | The loop test: the photo card that becomes frame 0; the seam must be exact; lists every state the photo resets | `cz9_g5_loop.png`, `loop_test/strip.png` (exits 1 unless the seam is 0 of 255) |
| `sound_v9/` | Tomas's recordings for the rain and the thunder, with how each is used | |

v1–v8 are not imported by V9. `cast_cz2.py` got one opt-in hook (`EVA_PH`, empty by default) for Eva's new phone poses and their free arm;
v1–v8 were not re-rendered to compare. `cz9_sit_*.png` are the sheets Tomas approved the pose on; they were not redrawn after the polish.

**Cold tests (two fresh viewers each, 12 Dec):** Eva photographing him one-handed 2/2; "photographing the robot" failed in five variants over two
tests (the robot sits 165 px from her, the arm is 172 px), a selfie with it read 2/2 with a hedge; the ending's meaning read 2/2 after the
caption ("just a slogan on a postcard", the cycle repeats); the way back to the start still reads as a reset device, not a cause (the cost of
the photo ending, Tomas's pick; viewers saw the last six frames only).

**Known notes:** in the TWO camera the label is cropped to "ZONE", the sign's bottom edge shows above the title bar, the cat is cut by the
frame edge in shot 2; the cup on the sofa's arm stands in front of Eva's hip; Eva's skirt reaches the left frame edge in the wide.

**Next:** animation (about 19 s, 14 shots): a silent cut with the motion measure and a cold mute test first, then sound (the rain and thunder
from `sound_v9/`, a synthesised low rumble under the thunder), then QA. In-betweens still to draw: the foot leaving the slipper, the robot
stepping into them, the medal's bounce, Eva swinging the phone back to him before his forced pose.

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

Lesson: [`docs/lessons.md`](../../docs/lessons.md) No. 290.
