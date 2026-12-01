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

## Grill (1 Dec): picks

| decision | pick |
|---|---|
| material | the 16 frames + edit E3 (third of four), E3 only inside the window: the edits are full redraws (static parts correlate 0.80-0.95), E3 keeps the slot, its brain sits whole in the window |
| driver | pressure chain: kidneys fill the bladder → it pushes the brass rod → the pointer tips → the lattice slides open → the brain confesses → the fist wrings → the tap opens → relief → refill |
| frame 0 | the release |
| bars 2-5 | refill, two false starts (bars 3, 4: rattle, the lattice holds), bar 5 gives |
| layout | 0.80, lifted: the bowl ends at y 1524; the painting's edge sinks into the dark |
| title | FULL / DISCLOSURE, one gold layer on the dark wall right of the tap |

## Stage A (stills)

- `src/stage_a.py`: plate = frame 05. E3 registered (affine ECC, 0.7 px), tone-matched in the cell (brain and darkness
  separately), sharpened to the master. Masks: lattice (geometry), brain (E3, L>32), pointer (L>44 in a polygon),
  rod, crank+fist (GrabCut), tap arms. Underlay: the wall behind the fist and its shadow rebuilt from the same
  columns 190 px higher (the grain runs vertically), toned by the wall around it; the base plate under the arm from
  brass; the recess behind the hand one smooth back; the tap's knob kept.
- `src/rig.py`: `pose(lat, brain, hand, rod, crank, tap, blad, glow, flow)`. The lattice slides right behind the
  iron ring (the ring stays, as frames 09-11 show). The bladder is a smooth warp (brackets, collar, neck fixed),
  -0.12..+0.09 tested without tearing (`board/bladder_range.jpg`). Rest pose = plate except the cell.
- `src/look.py`: layout, title, the maker's plate on the ledge under the brain box, candle flicker (whole cycles
  per loop), finish.
- Boards: `still_f0_release_1080.png`, `still_phone_270.png` (release | rest), `parts_strip.jpg`.
