# Approved. (E16): Act VII acting sheet v1 (21 Dec, after Act VI v2 "proceed", committed a1420b6c)

Act VII = 0:52.1–0:55.8 (3.70 s, 3 shots, unchanged). No lines. Built on the Act I film machine (`rv_film4_act7.py`),
with the board's keys (rv_board4_act7) and seg4's beats. **The seam:** 7.2 ends on frame 0 exactly. Its last drawing
is 1.1a's (the camera without drift, the breathing at the film's t = 0), so the loop joins into Act I's 1.1a hold.

| Shot | s | Who | What moves, when | How |
|---|---|---|---|---|
| 7.1a | 0.80 | Don | a1: the room empty; his eyes down on the report's tail in his hand (0–0.40). a2 (cut on 0.40): his eyes up to REVIEW · TOMORROW on the crown, pleased (grin) | K (the board's two keys) |
| 7.1b | 1.40 | Don, the throne | b0: across the throne, eyes shut; his heel feels toward the red lever and stays a finger short (0–0.30), then finds the knob (0.30–0.45). **The click at 0.45**: the throne tips back properly (0 → 0.14, 0.45–0.75) with him on it, pleased. b2: it springs up and settles (a damped rock, 0.85–1.40); the heel back, chin down, eyes shut | code (P) |
| 7.2 | 1.50 | the robot's gripper | **= 1.1a**: the gripper comes out from behind the throne's column (0.20–0.85) and closes on the knob (0.85–1.05); then held as frame 0 (1.05–1.50). The camera's drift runs backwards and lands on the board's camera on the last drawing | code (P), the last 0.45 s = frame 0 |

Not done, on purpose:
- No fall in 7.1b: one fall per loop, and 1.1b is that fall.
- 7.1a doesn't animate the fold of the tail. The board keys carry it, held in his Gemini hand (D-report2).

## v2 (21 Dec, after the outside review of v1 and "Daryk")

| Shot | v2 |
|---|---|
| 7.1b, face | v1 cut between four board faces (grin → neutral with open eyes → pleased → squint), which reset his mood and snapped him to sleep. v2 eases one face (`rv_ease`, opt-in: lid, smile, lopsided corner): a small lopsided smile with half-shut eyes (0–0.45), then on the click the big smile, the lids lower (0.45–0.70), then the smile goes and the lids close (0.90–1.25). At the end it IS kit's squint (7.2's face) |
| 7.1b, heel | it lands on the knob's top edge (+6, −3): 72 % of the red knob seen at contact (v1: 18 %). At (+8, −4), 88 %, his shoe left the frame as the throne tipped |
| 7.1b, camera | no drift in 7.1b and 7.2 (both T, the same drawing). A drift in either made a zoom jump at the cut. The throne's rock is exactly level by 1.30 |
| 7.2 | out from behind the back (0.15–0.60), **a hesitation** (0.60–0.72), the jaws spread (`A1.gripper(jaw=…)`, opt-in: 0 draws as before, 1.1a, 1.1c and 7.2 stills identical), a straight aim down at the knob (0.72–1.05), a quick grip (1.22–1.30), then **frame 0 held 0.20 s** (v1: 0.45). With 1.1a's 0.40 s, the seam is ~0.6 s still |
| the seam | the act's film time runs to 0, so the breathing runs on across 7.1b → 7.2 and into Act I. Pixels over 24: the seam 3, the cut 7.1b → 7.2 2002 (an ordinary drawing step is ~2800) |

Not changed: the gripper's colour (K1 v7 is locked: a lighter metal would change frame 0 or jump at it), 7.1a's board keys.

## v3 (21 Dec, review of v2: face LOCK; Tomas A: K1 stays)

| Shot | v3 |
|---|---|
| 7.1b, knob | the knob goes down 4 units under his heel (0.42–0.48), stays down while he rides it, and springs back when the heel leaves (0.85). The heel goes down with it. `dh_props.KNOB_DY` is opt-in: the throne draws byte-identical by default (4 states checked), and the E16 stills are identical |
| 7.2, grip | three states. Approach: the jaws spread wider than the knob (`jaw` 2.3). Capture: they come down past the knob's top on both sides of it, slowing over the last 0.2 s (1.00–1.22). Grip: they close and rise into K1's pose (1.22–1.30). Frame 0 is unchanged (the seam: 3 px) |

Not changed: K1's final grip on the knob's top (Tomas A: K1 locked). Don's face stays locked. He is asleep in 7.2, so the life layer's blink draws nothing new there.
