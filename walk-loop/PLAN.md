# WALK (working title): plan after measuring

16 generated frames walk_01..16 (941x1672, set to 1080x1920): a Renaissance man walking on a wooden treadmill in a
Gothic niche, a brain in a brass tray on his head, a brass hip drum with ivory linkages on his legs, a chain from the
drum to the treadmill's sprocket, a marble block at the right.

## Measured (266x266 mean abs difference)

- Step between neighbours 4.9-7.6 (median 5.7). Join 16 -> 01: 4.2, the smallest of all: the set is one gait cycle.
- Camera, torso, head and hip drum stay within 1-2 px in every frame. Brightness 48.8-50.4 (01 a little brighter).
- Still areas boil (each frame is a redraw): columns 1.9-3.2, carved base 4.0, brain 4.7. The treadmill 15.1: its
  slats are redrawn every frame.
- The frames are poses, not a walk on a belt: the planted front foot stays at x~500 through 01-05, then the planted
  foot is at x~150 in 06 (350 px in one frame). The ivory linkages cross in 06-09 and 12-15 and are parallel in the
  rest. Morphing them would skate the feet and double the linkages.

## Build

One plate from walk_01 (niche, statues, man above the hem, brain, drum). Legs, linkages, belt, rollers, sprocket and
chain rigged in code from walk_01's drawing, driven by one gait clock: the stance foot moves back at exactly the belt
speed, the swing foot arcs forward, the belt's slats scroll at that speed, the chain and rollers turn with it. The 16
frames are the pose reference (knee lift, stride, heel strike), not frames of the film. Everything periodic divides
225 frames (5 bars of 3/4 at 120 BPM).

Open decisions go to /grill-me before any still is made.

## Status, 3 Dec: v02 polish test (0.00–1.46 s)

Code in `src/` (run from the build folder that holds `src.npy`, the masks and `plate_raw.npy`; sources and MP4s stay out of git):
`plate.py` (clean plate), `brain.py` (edit 4's brain on walk_01's tray), `rig.py` (leg puppet), `arms.py` (arm swing), `anim.py` (the frame: `python3 anim.py OUT FPS k k k …`).

- **Arms:** the near sleeve bends about the shoulder (warp, no hole); both hands are sprites over the wall copied along its grain, split on the measured edge where the near hand meets the far one. Near heel strike: near hand back, far hand forward; ±2.9° (≈22 px at the hand, ≈5 px at 270 wide); each hand lags its forearm by one frame. No finger animation.
- **Feet:** toes up 18° at heel strike (was 10°); trailing heel lifts from p 0.40 (was 0.48). Planted heel against a belt mark: 0.0 px slip through stance.
- **Crank:** axle (466,850) at the end of the ivory link, pin radius 20, one turn per stride, pins opposite at opposite heel strikes; the far pin is half a turn round. A rigid rod can't follow both the pin and the thigh (≈10 % length change), so the rod is two ivory pieces sliding in each other (≤21 px).
- **Open:** brain takeoff/landing jolt on the first jog step, full 225-frame render, sound, title, maker's plate, finals.

## Moved

AUTOPILOT now lives in [DITreneris/incrediblez](https://github.com/DITreneris/incrediblez) `walk-loop/` (branch `walk-v02`). This branch is kept for history; do not build on it.
