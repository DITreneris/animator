# PAIN

A 7.5 s seamless loop (1080×1920, 30 fps, 225 frames) from the "pain" set of generated stills:
a brain with a bell in it, a knife over an ivory hand, a red thread, a crank wheel, in the oak
cabinet of the anatomical-machine series.

**What it says:** the finger is ivory; it is the brain that hurts.

| | |
|---|---|
| 0.46 s, 2.75 s | the wheel pulls the rope taut, the blade lands on the fingertip |
| 0.71 s, 3.0 s | the knife lets go, the striker flies into the bell, the brain flinches, one drop falls |
| 5.3 s | third stroke, in slow motion: the brain flinches and the bell rings **before** the blade arrives |
| 5.7 s | the finger ducks and the blade comes down on nothing |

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

Known limits: the taut rope crosses the wheel hub and the wrist cuff for the frames it pulls; the
third bell rings with no striker, on purpose; the drop is about 20 px across in a 1080 frame.
