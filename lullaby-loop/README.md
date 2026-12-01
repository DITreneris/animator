# LULLABY

A 7.5 s seamless 9:16 loop: a womb with a glass window rocks an ivory cradle through a brass rod; a brain lies
in the cradle. Something is in the window. Built from 16 generated frames and a handful of generated edits of
one of them.

| | |
|---|---|
| Files | `lullaby_1080.mp4` (one pass, the one to post), `lullaby_1080_x3.mp4`, `lullaby_cover.png` (frame 0) |
| Format | 1080x1920, 30 fps, 225 frames, H.264 + AAC, BT.709 |
| Sound | -15.3 LUFS, true peak -1.5 dBFS after AAC |
| Gate | `tools/loop_gate.py --subject 380,760,710,1410`: PASS (seam 0.72 against a median step of 0.64) |

## The loop (picture clock; the file starts at 3.6 s)

| Bar | Machine | Window |
|---|---|---|
| 1 | push 0.42 | fog |
| 2 | push 0.62 | horns in smoke |
| 3 | push 0.80 | one face: closed mouth opens into a grin (optical-flow morph) |
| 4 | pushed and held at 0.84 | the same face comes closer, sinks into smoke; the window is dark for 0.5 s |
| 5 | the blow throws the cradle to 1.0; it rings down | a hand hits the glass at 6.0 s, leaves breath and a print that dries |

The brain swells with each push, beats fast in the dark, flinches three frames after the blow. The light on the
wall dims with each push. The frame shakes 4 px for four frames at the blow and at no other time.

## Frame rates

`lullaby.py` computes a frame for any moment, so `FPS=60 ./build.sh` renders 450 true frames (54 was also
rendered once: 405 frames). The time-continuous code reproduces the 30 fps frames to within rounding.
At 60 fps the gate's subject check (L2) is unstable on this picture: the measured width of the figure flips
between 31 and 45 px with the grain seed, for the same frames. On the rendered frames the join inside the
window is 0.17, the same as the step from frame 0 to frame 1.

## How it is built

- Only frames 01-08 are used (09-16 mirror them). `build.py:key_morph` morphs between neighbours by measured tip.
- Everything behind the glass is painted in the peak frame's coordinates and carried by per-key affines of the
  brass ring (`prep.py`), so the window content moves with the womb.
- Generated edits are registered with `register.py`. The right fringe is a hand on the rod; it rides the rod's
  rigid motion from two tracked pins.
- `sound.py` writes events on the picture's clock and turns them by the same START as the frames. Events are
  made once and reused in all three cycles, or the loop does not close.

## Lessons

- Measure the loop before polishing it: "it lacks intensity" was a largest frame step of 2.0 and a held bar at
  0.5. A loop needs one event several times larger than anything around it (here 5.5 against 1.7).
- The blow needs room: hold the cradle below full tip (0.84) so the blow has the last part to throw it.
- An empty beat before the blow, but not an empty window: keep the smoke, so the hand comes out of something.
- Different generated poses of one character cannot be dissolved into each other; they read as replacement
  portraits. Morph only between like poses (closed mouth -> grin), and move one drawing for the rest.
- Three generated hands are three hands. Use the two that are the same hand; do the rest by scale and tone.
- Start the file where the hook is, at a point of zero velocity: the first start (mid-push) failed the gate's
  subject check, the top of the push passed.
- A cradle shadow on a wall that is already black measures 0.3 levels: drop effects that cannot be seen.
- A louder blow costs loudness elsewhere: +2.4 dB of contrast moved the mix from -14.4 to -15.3 LUFS.
