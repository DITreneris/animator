# Approved. (E16): Act VI acting sheet v1 (21 Dec, after Act V v3 "commit and push" + "proceed")

Act VI = 0:39.8–0:52.1 (12.28 s, 13 shots, unchanged). Built on the Act I film machine (`rv_film4_act6.py`), reusing
seg2's moves (6.4 push, 6.5 hover, 6.9 rise, 6.10a turn). The life layer under every shot; Don's one line lip-synced.
Protect-list 1 lives here: **why Don holds back** must read from his eyes in 6.4–6.7 (screen → his own face → the
robot in his throne / the crown → the hand back).

| Shot | s | Who | What moves, when | How |
|---|---|---|---|---|
| 6.1 | 1.00 | the robot, Father's empty chair | the screen's rim glows on the chime (0.15–0.45); **the empty chair still rocks on its short leg and settles** (he has just got up: 1.8° decaying, gone by 0.6); Father's eyes on the screen | code (P) |
| 6.2 | 1.20 | Father's finger | K2 v7 (locked file), held; the life drift on its pixels | held |
| 6.3a | 0.40 | Father, Sofía, the robot | the three heads turn to Don (eyes first 0–0.12, head with them to 0.28) | code |
| 6.3b | 0.40 | the Client, Pam | the same turn, off left (0–0.28) | code |
| 6.4 | 1.20 | Don's eyes | the push in (seg2); **his eyes go from the screen's text down to his own face on it** (0.25–0.60), then still: he reads | code |
| 6.5 | 1.00 | Don's finger | D-point (the cut is the rise, the same gesture as 3.4), the fingertip drifts up 3 units and hovers, a finger short | code (P) |
| 6.6 | 0.80 | Don's eyes, face | **eyes to the robot in his throne, up to the crown** (0.05–0.35); the face neutral → hard on 0.35; **the hand frozen** | code (K) |
| 6.7 | 1.20 | Don | fists on his hips (the cut is the pull back); held, breathing only. **The silence starts (2.0 s with 6.8, never trimmed)** | held (K) |
| 6.8 | 0.80 | Sofía | the HR card (the Gemini patch), held | held |
| 6.7b | 1.38 | Don | eyes up to Father (0–0.25), **0.30 DON "...Tomorrow?"** lip-synced, dry, calculating | code |
| 6.9 | 1.00 | the robot | seated, dead still 0.40 s; then up and rolling aside to its mark (0.40–0.85), stiff | code (K + P) |
| 6.10a | 0.90 | the tag | TODAY under Father's pinch, turned on 0.45 → TOMORROW; **the tag swings and settles** (from 0.50) | code (K) |
| 6.10b | 1.00 | Don | F6 held (chair folded, the report, the tail on the floor); **Don's eyes follow Father out to screen right**; the exit is the cut to 7.1a | code |

Not done, on purpose:
- **6.2:** the screen's change (HUMAN APPROVAL REQUIRED → APPROVER: CEO) happens on the cut from 6.1. K2 is a locked file, so the screen can't be redrawn inside the shot.
- **6.10b:** Father doesn't walk out. In v1 a slide with no walk read as "moves by itself", and the chair is held inside the F6 paint.
- **6.1, chair:** the chair's physics shows as the settle after he gets up. Father is already standing in 6.1, so his rise is not on screen.

## v2 (21 Dec, after the outside review of v1 and "proceed")

The review's cause 1: Don had no face for "reading". `confused` and `hard` both pull the brows down, so the act read angry → neutral → angry. v2 gives him a sandbox face, `rv_dawn`. It is opt-in and only in this film; kit is untouched.

| Shot | v2 |
|---|---|
| 6.3a | turns from the screen (up) to Don, a bigger turn. Sofía 12 units further left, with the camera 6 units left and 6 % wider (at 14 / as drawn: CAST cut at the left edge) |
| 6.4 | level brows; his eyes go from the text down to his face (0.25–0.60), his right brow rises (0.55–0.75), the mouth parts (0.60–0.80), then still: "wait, that's me" |
| 6.5 | hand row `point`, a fingertip raised to a screen above, aimed at its middle. The D-point paint's hand turns at its wrist along the forearm (30°) and stops a finger short of the screen's ring (0.10–0.60). `rv_gemini_hands.WRIST_TURN` is opt-in: empty draws as before |
| 6.6 | the review's beats: on his portrait (0–0.12), down to the robot's body (0.12–0.25), a jump up to the crown (0.25–0.40) and the eyes stay there; the lower lids narrow (0.40–0.55), the brows come down and the mouth presses (0.55–0.70), then still. The hand stays frozen and aimed |
| 6.8 | the plant at 80 % (less contrast); her eyes on Don. The camera is unchanged: her hands are the Gemini patch on the finished still |
| 6.10b | the life drift's pull showed the set's lower edge. A new check, `edge_band`, caught it on v1's frames (16 frames, all 6.10b, none elsewhere); with the check in the gates the drift chose another sign |

Not changed: the portrait's size on the screen (the same screen is in K2 v7, locked) and 6.8's camera.
