# Ruby holds the microphone out to a guest (reusable rig)

**The arm is only ever held out. The folded arm (microphone at her own mouth) is DELETED (Tomas, 27 Dec: "kad daugiau nematyčiau tokios rankos niekada"):** the clips `idle`, `extend` and `retract` are gone and `Rig.draw` raises an error if anybody asks for it. For Ruby talking into the microphone take a whole drawing: `characters/ruby_library/ruby_R01.png` with our lips, gaze and blink (`episodes/inserts/word-of-mouth/wom_02_ruby.py`, *Toothgate*), or [`../ruby-talk/`](../ruby-talk/), a moving take. `Rig.body` on its own has no left arm; for an empty arm use `arm_down()` in `ruby-tv/03-dad/work/film.py`.

One drawing of Ruby (`ruby_mic_listen.png`, from a Gemini take of 24 Dec 2026) and her arm in three pieces: sleeve, forearm, hand with the microphone. `ruby_mic.py` moves them; the lengths never change. Rebuilt 25 Dec after an outside audit (8.1/10: the microphone hid the guest's face, the elbow was stiff, the hold had a fixed length).

    from ruby_mic import Rig
    R = Rig()
    im = R.frame(t, im, target=(876, 1172), k=.62, talk=1.9, hold=2.4, lips=line.pose)

| Parameter | What |
|---|---|
| `target` | the guest's mouth on the canvas; the microphone stops below and before it (`clear`, px of her own size) |
| `at`, `k` | where she stands (her bottom-left corner) and her scale; `at=None`: `R.place()` finds the distance that leaves the arm bent about 22 degrees |
| `talk`, `hold` | when the eyes go to the guest; how long |
| `mic_angle` | degrees at the guest (0 lying, -90 upright); `None`: by itself |
| `elbow_bend` | the least bend in the stretched arm, 14 degrees |
| `gaze` | `guest`, `camera`, `auto` |
| `lips`, `blinks` | a pose of `ruby-tv/01-otto/film/lips.py` by time; blink times |

- After a frame: `R.short` > 0 means the guest is that many px out of reach (raise her floor or `k`); `R.elbow` is the bend.
- The hold as a clip, for one guest height: `ruby_mic_hold.webm`, 1920x1080, 30 fps, loops. `python3 ruby_mic.py` rebuilds it; `export(target=...)` makes it for another height.
- She ends at the skirt: keep that on the frame's edge or behind a desk. The guest stands to her right.

- `lips` needs `lips.py`, `moves.py` and `voices/times.json` of the Dr. Otto film (on `main` since 25 Dec); without them she keeps the closed smile and the arm works the same.

## The gag: a live interview
Tomas, 25 Dec: keep it as a reusable gag for live interviews. Not used in a film yet; the demo had Otto and Benny as guests.

| Use | How | State |
|---|---|---|
| Plain interview | cut to her with the microphone already out, the guest answers | |
| Cut off | `hold` shorter than the guest's line: the microphone leaves while he is still talking | proposal |
| Dead air | a long `hold`, the guest says nothing, she keeps smiling | proposal |

It belongs to the broadcast: LIVE captions, no bubbles.

## Sizes: by the heads, never by eye and never by full height
Waist-up, the eye compares heads. On the season's line-up the heads are nearly one size; measure hair or hat to chin on the drawing and scale the guest to Ruby's head (470 * k px). Used in the demo: Otto 1.10 (with the mirror band), his top level with hers; Benny 1.20 with his hat (his face is Ruby's size), the hat about 95 px above her hair. Scaling by full height made Benny's head 1.6 times hers (25 Dec, rejected by Tomas).
