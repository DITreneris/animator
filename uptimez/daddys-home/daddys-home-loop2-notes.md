# Daddy's Home, loop 2 "find my money": closing notes (25 Dec 2026)

1080x1920, 30 fps, 59.83 s, 1795 frames, -15.6 LUFS. The master (`film_1080.mp4`) is not in git. The plan and Tomas's picks live in the claude.ai Project (`daddys-home-loop2-office-plan-v1.md`).

## Build

Drawings are made at 1080, twelve a second; shots whose camera moves are drawn thirty a second.

```
cd uptimez/src
python3 dh_loop2_film.py draw OUT PART PARTS            # every shot of our own
python3 dh_loop2_film.py jump OUT rw_jump_v1.mp4        # 4.2, Runway
python3 dh_loop2_film.py wipe OUT rw_wipe2_v1.mp4 ../daddys-home/runway/loop2_wipe_work_v1.png     # PAN, 4.0, 4.1
MASTER=1 python3 dh_loop2_film.py join OUT OUT/film.mp4 # 540 and 1080
```

`dh_loop2_say.py fix` places the bubbles again (`loop2_bubbles.json`) after any change of a camera or a pose.

## Who does what

| File | Job |
|---|---|
| `dh_loop2.py` | the shots: people, camera, order; every other file is installed from here |
| `dh_office2.py` | the empty office and its cameras |
| `dh_gem_hands2.py`, `dh_mom2.py`, `dh_holds2.py`, `dh_insert2.py`, `dh_back2.py` | painted hands, Mom, held things, inserts, Don from behind |
| `dh_don_faces2.py`, `dh_talk2.py` | Don's faces, every mouth |
| `dh_move2.py`, `dh_enter2.py`, `dh_act2.py`, `dh_fix2.py` | actions, the guards' way in, the lean of the whole body, repairs |
| `dh_cut2.py`, `dh_wipe2.py`, `dh_cam2.py`, `dh_press2.py` | step 7b: Don to the throne in one move, the wipe, the cameras of the cuts and the search, Father's press |

## What it taught

1. **A lean must take the whole figure.** `dh_act2` wrapped `don_zipped`, but the raised-hand poses draw Don through `A7._dz`: the body leaned, the zip and the collar stood still, the shirt showed. After wrapping a drawing function, look for every other name it is reached by, and look at each acted shot at full size.
2. **A press needs a target the arm can reach.** Moved to the office, Father's finger landed on the robot's face. His arm does not reach the HR card without covering that face; the antenna's ball is at the height of his hand. Arm up over several drawings, contact, the robot goes down, springs back, and only then the green.
3. **Making one shot closer can spoil the next cut.** The new 9.4' looked like 9.5 with Father gone. After a camera change, compare it with both neighbours: the same size of the same person needs one camera or x1.3.
4. **Mouths alone read as a slide show.** Shots where only the mouth moved were called that. Each spoken shot gets one move of the body.
5. **The camera carries a new scene in.** Mom had appeared from nowhere and spoken in 0.2 s; the camera now goes to her, she is already at work, and only then speaks.

## Covers (both loops, 25 Dec)

`covers/`, drawn by `src/thumb_dh_loops.py OUT 1|2 D` (one loop a process). Picked: loop 1 `dh_loop1_cover_D.png` *I'M THE CEO.*, loop 2 `dh_loop2_cover_D.png` *FIND MY MONEY.*; in reserve `dh_loop2_cover_C.png` *DADDY'S HOME.* D is A after an outside review: the camera a tenth closer, the title up to the app's own controls, nothing redrawn. The `_checks` sheets show the first A, B, C.
A camera closer than the film's cut Father's leaning head along a slant: the sheet he is bent on was as wide as the frame. `dh_act2.MARGIN` widens it, 0 for the film.
