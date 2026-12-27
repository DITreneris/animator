# Ruby holds the microphone out to a guest (reusable rig)

**Use it only with the arm held out (Tomas, 27 Dec).** At her own mouth the rig mirrors that hand and shows us the palm, which a real hand cannot do. For Ruby talking into the microphone take [`../ruby-talk/`](../ruby-talk/) (a moving take), or library pose R01 as a still body with our lips, gaze and blink: `episodes/inserts/word-of-mouth/wom_02_ruby.py` (*Toothgate*). For a film where she does both, use `talk_()` in `ruby-tv/03-dad/work/film.py`: one hand at her mouth and out. `Rig.body` on its own has no left arm; for an empty arm use `arm_down()` in the same file.

One drawing of Ruby (`ruby_mic_listen.png`, from a Gemini take of 24 Dec 2026) and her arm in three pieces: sleeve, forearm, hand with the microphone. `ruby_mic.py` moves them; the lengths never change. Rebuilt 25 Dec after an outside audit (8.1/10: the microphone hid the guest's face, the elbow was stiff, the hold had a fixed length).

    from ruby_mic import Rig
    R = Rig()
    im = R.frame(t, im, target=(876, 1172), k=.62, talk=1.9, hold=2.4, lips=line.pose)

| Parameter | What |
|---|---|
| `target` | the guest's mouth on the canvas; the microphone stops below and before it (`clear`, px of her own size) |
| `at`, `k` | where she stands (her bottom-left corner) and her scale; `at=None`: `R.place()` finds the distance that leaves the arm bent about 22 degrees |
| `talk`, `hold` | MIC_IDLE before the arm goes; MIC_HOLD, as long as the answer |
| `mic_angle` | degrees at the guest (0 lying, -90 upright); `None`: by itself |
| `elbow_bend` | the least bend in the stretched arm, 14 degrees |
| `gaze` | `guest`, `camera`, `auto` |
| `lips`, `blinks` | a pose of `ruby-tv/01-otto/film/lips.py` by time; blink times |

- MIC_EXTEND 11 frames, MIC_RETRACT 9 (at 24 fps; any fps works). Shoulder first, then elbow, wrist last; it slows into the guest and settles.
- One hand all the way, but at her mouth this rig draws it wrong (above).
- After a frame: `R.short` > 0 means the guest is that many px out of reach (raise her floor or `k`); `R.elbow` is the bend.
- Phases as clips, for one guest height: `ruby_mic_idle / extend / hold / retract.webm`, 1920x1080, 30 fps; idle and hold loop. `python3 ruby_mic.py` rebuilds them; `export(target=...)` makes them for another height.
- She ends at the skirt: keep that on the frame's edge or behind a desk. The guest stands to her right.
- A guest much lower than her: the microphone brushes his cheek for about 2 frames on the way.

- The four clips join without a jump in this order: idle (any number of times), extend, hold (any number of times), retract, idle. Checked on the pixels 25 Dec: the breath is at the same point at every join.
- `lips` needs `lips.py`, `moves.py` and `voices/times.json` of the Dr. Otto film (on `main` since 25 Dec); without them she keeps the closed smile and the arm works the same.

## The gag: a live interview
Tomas, 25 Dec: keep it as a reusable gag for live interviews. Not used in a film yet; the demo had Otto and Benny as guests.

| Use | How | State |
|---|---|---|
| Plain interview | she asks, the microphone goes out, the guest answers, it comes back | the demo |
| Cut off | `hold` shorter than the guest's line: the microphone leaves while he is still talking | proposal |
| Dead air | a long `hold`, the guest says nothing, she keeps smiling | proposal |

It belongs to the broadcast: LIVE captions, no bubbles.

## Sizes: by the heads, never by eye and never by full height
Waist-up, the eye compares heads. On the season's line-up the heads are nearly one size; measure hair or hat to chin on the drawing and scale the guest to Ruby's head (470 * k px). Used in the demo: Otto 1.10 (with the mirror band), his top level with hers; Benny 1.20 with his hat (his face is Ruby's size), the hat about 95 px above her hair. Scaling by full height made Benny's head 1.6 times hers (25 Dec, rejected by Tomas).
