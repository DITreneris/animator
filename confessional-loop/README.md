# CONFESSIONAL (working title) — 7.5 s loop from 16 generated frames

A wall cabinet: a brain behind an iron grille at the top, a brass pointing hand under it, two kidneys
feeding a translucent bladder through tubes, an ivory fist on a crank at the bladder's side, a brass tap
into a stone bowl, a candle on the left, a half-open door on the right.

## Measurements (`src/measure.py`, 266x266 mean |diff|)

| | value |
|---|---|
| step between neighbours | median 0.96 (0.00 to 1.99) |
| join 16 → 01 | 0.60 |
| still areas (candle, kidneys, bowl, cabinet, walls) | **0.0 in every frame**, pixel-identical |
| frames 05 and 06 | identical (step 0.00) |
| brightness | 47.8–48.6 |

**Build:** not sixteen renders and not one cycle to keep. One master with sixteen local edits: only four
zones ever change (map: `board/changed_map.jpg`). So: one plate (frame 05), and every moving part a rig
on the frame clock, posed from the frames.

## What the frames show, zone by zone

| zone | frames | what happens | usable as is? |
|---|---|---|---|
| grille over the brain | 07–14 | the grille slides right into a pocket in the wall; the window opens | no: frames 07 and 13 show **two brains**; the slide has 4 positions |
| brain | 08–12 | bigger, leaning to the opening | pose reference only |
| brass pointer + slot | 08–13 | the hand drops, a slot opens above it | two drawings, rig as a hinge |
| fist on crank | 01–03, 10–15 | the crank arm turns a little | one cut-out, turned about its pivot |
| bladder | 09–16 | squeezed and shifted; the wood behind it is redrawn | warp in code; wood from the plate |
| tap handle + stream | 08–13 | handle turns; a thin stream into the bowl (10–11) | handle rigged, stream drawn |
| door | 02–03, 10–15 | edge moves 1–2 px | hinge rig, small |
| candle | none | flame never moves | flicker in code |

## Story the frames imply (cause and effect)

The fist wrings the crank → the bladder is squeezed → the pointer drops (accuses) → the grille slides
open → the brain leans to the opening (confesses) → the tap opens and the bowl receives → the grille shuts.
Confession as relief. The kidneys refill the bladder through the tubes, so the loop restarts by itself.

## Plan (to be grilled)

- Clock: 225 frames = five bars of 3/4 at 120 BPM.
- One image needed before stills: frame 01 with the grille removed, brain fully visible (to uncover the
  brain as the grille slides). Everything else comes from the frames and code.
- Open decisions: frame 0 (rest or release), the build across the bars, title wording and place,
  layout (the bowl and stream sit at y 1500–1780, inside the apps' caption zone), maker's plate place.
