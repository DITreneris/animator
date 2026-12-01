# PAIN

A 7.5 s seamless loop (1080×1920, 30 fps, 225 frames) from the "pain" set of generated stills:
a brain with a bell in it, a knife over an ivory hand, a red thread, a crank wheel, in the oak
cabinet of the anatomical-machine series.

**What it says:** the finger is ivory; it is the brain that hurts.

| | |
|---|---|
| 0.43 s, 2.7 s | the wheel pulls the rope taut, the blade hangs, then drops on the fingertip |
| 0.70 s, 3.0 s | the knife lets go, the striker flies into the bell, the brain flinches and reddens for 0.8 s, one drop falls and lands on the blade |
| 4.7 s | third stroke: the wheel slows to a fifth of its speed and the brain starts to redden |
| 4.9 s | the brain flinches and the bell rings **while the blade is still in the air** |
| 5.7 s | the blade lands; the brain has already had it and does not answer again |

Posted cut: `build/pain_1080_organ.mp4` (soundtrack B). Cover: the third stroke, brain flushed, blade in the air.

## How it is built

A puppet from two stills, not a morph of sixteen (see `docs/rules-loops.md` §7–9):

- `sources/A_master.png` is frame 10 of the set. `sources/P_clean.jpg` is one edit of it with the
  knife, bell, striker, cords and crank knob removed. `src/prep.py` puts the plate back on the
  master (affine ECC on the untouched parts). Sources are not in the repo.
- The picture is the master everywhere except behind the moving parts and the whole wheel.
- Knife, bell, striker, index finger and knob are cut-outs turned on their pins; rope (a catenary
  of fixed length) and thread are drawn; the wheel's grain turns under fixed light.
- The brain's flinch is a warp of the same drawing (4.5 % swell, a flush). The drop is drawn as
  liquid: it beads at one point, sags on a neck, lets go, accelerates, flattens, dries.
- `src/timeline.py` is the one clock: frame → wheel → knife → finger → thread → striker → bell.
  The wheel slows through the third stroke; frame 225 is frame 0.
- The maker's plate (PROMPTANATOMY.APP) is painted into the panel between tray and knife.

Two soundtracks, both on the same clock: `A` the machine alone, `B` the machine under a droning
organ (open fifth on D, the Dies irae opening after each bell, a sub that ducks under it).

    ./build.sh        # needs the two files in sources/

## v02: what two cold mute tests changed

Three fresh viewers read frame grids with no sound and no explanation, before and after.

| Beat | v01 | v02 |
|---|---|---|
| wheel, rope, knife on the finger | 3/3 | 3/3 |
| the brain reddens after the cut | large size only | 3/3, at phone size too |
| a drop falls from the brain | missed by all | 3/3 named it, large size only |
| third time the brain reacts first | fine-step sheets only | 3/3, hinted at phone size |
| the ending | misread by all (the finger's duck) | 3/3 (no duck: the blade lands, the brain stays quiet) |

Changes: the duck is cut; the flinch is 8 % and 0.8 s (was 4.5 %, 0.4 s) and the dark wood dims with
it; the third stroke is keyframed so the flush is over before the blade lands; the drop falls
230 px onto the blade and its mark rides with the knife; the knife hangs, drops, quivers and casts
a shadow; the slack rope swings. After the second test: the wheel keeps turning through the third
stroke (all three viewers took a near-stop for a hung video) and only dark wood dims (one viewer
saw the hand "go grey"). Those last two fixes have not been re-tested.

Known limits: the taut rope crosses the wheel hub and the wrist cuff while it pulls; the third
bell rings with no striker, on purpose; the drop is about 20 px across and is not visible at phone
size; no viewer could see the thread or the striker move, they infer that link from the layout.
