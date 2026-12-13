---
name: "motion-test-one-move"
description: "Use before animating a hard move in a Hoodyz (ME + MY AI) film (a leap, a walk, a pickup, a falling or handed-over prop, a phone swing): build and test that one move alone before the full motion pass."
---

# Motion test: one move

A hard move is tested alone, on its own frames, before the film is animated. Worked five times on *Comfort Zone* V9 (`hoodyz/comfort-zone/walk_v9.py`, `robot_v9.py`, `medal_v9.py`, `pickup_v9.py`, `phone_v9.py`; lesson 291).

## Build

1. One file per move, named for it, on the film's master scene and timing sheet: a `state(n)` for its frames only. The film later calls this function; nothing is copied.
2. Write the move's plan at the top of the file in plain words: who, what, contact frames, what is physics.
3. Physics is computed, not keyed: a projectile under one gravity constant for the whole film, a bounce with a restitution, rolling with spin = distance / radius, a held thing as a pendulum from the hand. A fall starts from rest and speeds up; an even drift reads as floating.
4. Limbs have fixed bone lengths: print the reach for every contact (foot on the floor, hand on the prop) and fail if it is out of reach. Change the pose, never stretch.
5. Measure the gaps the move depends on, on pixels (hair under a sign, a foot short of a line).
6. Render at 540×960 through an ffmpeg pipe, the clip two or three times over, plus a figure: 16 frames of the move in a 8×2 strip with frame numbers. Test renders are not committed.

## Test

1. A 10 fps sheet of the clip (15 fps for moves under a second) under a neutral name in a fresh folder.
2. Two fresh general-purpose agents, given only that sheet: what happens step by step; who notices; does anything teleport, slide, float, stretch or snap, and in which frames.
3. Fix what both name. Run again with new viewers.
4. The same misread three times: change the gesture (a walk into a leap, a hop into a slip off the edge), not its timing or its arc.
5. Send the clip and the figure to Tomas with what was measured, what the viewers read, and what is still open. Wait for his word before the next move.

## Limits

A viewer reading a 200 px tile cannot see spin or small swings. Say what the sheet cannot show rather than adding motion to satisfy it.
