# BLACKOUT

A 7.5 s seamless loop (1080×1920, 30 fps, 225 frames, five bars of 3/4 at 120 BPM) from the
"blackout" set of 16 generated stills: a brain and an eye on an iron-and-brass machine, a lamp, a
shutter paddle, a flywheel and its arm, in the anatomical-machine series.

**What it does:** the wheel turns once; its arm trips the shutter; the eye goes dark; the light comes back.

| time | |
|---|---|
| every bar | a wave runs up the tube from the eye; the brain beats when it arrives |
| 1.9–2.4 s | the arm rises, the paddle starts slowly and snaps shut on the bar; steam from the pusher; it bounces |
| 2.4–5.2 s | dark on the eye's side, the lamp still burning beside it |
| 5.2–5.9 s | the arm lets go, the paddle lifts fast, a warm wave runs out from the lamp |

## How it is built

- The 16 stills plus 7 in-betweens made in Gemini from neighbour pairs (22 keys), each registered
  to IMG_01 (affine ECC, mask off the moving parts). The keys are morphed by DIS flow; the shutter
  zone is never morphed.
- **Rigged in code, not generated:** the paddle (traced outline, turned about its hinge axis,
  ease-in snap, bounce, ease-out lift, its shadow on the eye), the spokes (one turn per loop over a
  rebuilt wall and pedestal), the arm (pin on a 24 px circle, rigid rod, sliding strap, knuckle),
  steam, flame flicker. The generated keys drew the tube in two shapes; brain and tube are locked
  to IMG_01 and relit per frame.
- Every periodic thing divides 225: 5 tube waves and brain beats, the flame's 13/29/47 cycles, one
  wheel turn. Steam and the relight end before the seam.
- The maker's plate (PROMPTANATOMY.APP) is painted on the iron crossbar right of the wheel.

## Sound

`src/sound.py`, on the picture's clock, written over three cycles with the middle kept.
**A** machine: ratchet on every beat, brain thud on each wave, the paddle's clank and bounce, two
hisses, the relight's whoomp, a drone (55.2/82.8/110.4 Hz, whole cycles per 7.5 s) that sinks in
the dark. **B** (posted): A plus a synthesised cello, A → C → F (tremolo in the dark) → E → A with
the light, tied across the seam. Look-ahead limiter, about −14 LUFS, true peak −1.3 dBFS after AAC.

## Outputs (build/, not in the repo)

`blackout_1080_cello.mp4` (post this on TikTok, Reels, Shorts), `_x3` (22.5 s) for elsewhere,
`blackout_1080.mp4` / `_x3` without the cello. `blackout_cover.png` is frame 80 (2.7 s): shut, steam.

## Lessons

- **A generated part that changes shape between keys must be locked to one drawing.** The tube
  straightened in keys 04–07 and doubled under the locked brain; at 2.3 s it snapped back.
- **Rig what the generator cannot keep rigid.** Morphing the paddle ghosted it; stepping it read as
  5 positions a second; the hinge rig is smooth and lands on the beat.
- **A linkage must be kinematically possible before it is drawn.** The generated crank pin could not
  drive a rod that short; a 24 px eccentric circle could.
- **Render review cuts at 540 and never block on a render.** 1080 with full-resolution flow took
  15 min; half-resolution flow and only the changed frames took 1–5.
- **Saturation for loudness clips after AAC** (+1.7 dBFS true peak from a −1.5 dBFS WAV). A
  look-ahead limiter held −1.3 dBFS.
- **Gate:** `tools/loop_gate.py --bpm 120 --beats 3 --bars 5 --subject 250,520,900,1100` PASS on the
  cello cut; `--validate` caught 5 of 5 planted faults.
- **Limits:** the small disc sways rather than spins about its centre; faint streaks remain behind
  the spokes; the plate's letters (about 11 px) read full screen, not at thumbnail size.
