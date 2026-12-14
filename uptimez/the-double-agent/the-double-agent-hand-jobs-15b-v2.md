# The Double Agent, part 15b: the hand jobs, v2

13 Dec 2026. Written before any hand is redrawn (Tomas: "mes nepaisome kanono ... taip, darom"). The canon was read
at DITreneris/uptimez `4ad7477` (`CANON.md`, `docs/rules-hands-and-phones.md`, `docs/rules-work-order.md`).
v1 (27 Nov) listed the script's hands under episode 15's library poses; this page lists every hand of 15b **as cut in
`da_15b_v8.mp4`**, the row and the function that draws it, and what v8 draws instead. Nothing here is drawn yet.

How a hand is drawn: `HANDS.md` and `docs/rules-hands-and-phones.md` (this page does not copy them). The redrawn
shots go in through `canon_enforce.setup()` and `canon_enforce.job(row)`; episode 15's `hand_lib_v4`, the Client's
`client_ps.hand`, insert hands and ovals are not used for them, and the routing of library poses to canon hands
(`da_canon15`, 13 Dec) is not the way: it changed the hand's drawing and kept the old arm and wrist point. Every still
goes through `canon_picture.check`, `hands_lr.check()` and `hands_lr.check_arms()` (plants failing first), then the
work order's whole-frame checklist at full size and 270 px.

## The table

"v8" is what the frame shows today. OK = looked at full size, nothing found. "?" = not yet looked at full size.

| Shot (time) | Who | Hand | Job | Canon row, function | v8 | To do |
|---|---|---|---|---|---|---|
| 0.1 (0:00) | Don | L / R | on the armrest / hanging | `clutch` (`canon_hands.clutch`) / `quiet` v8 | ? | still + picture check |
| 0.1 | robot | front / back | on the arm post / hanging | gripper / rest (the robot's own two) | ? | still |
| 0.1c (0:01-0:05) | Don | L | flung after the throne, then points, then falls to his side | `palm` -> `point` (level) -> `quiet` | the thumb jumps when the forearm crosses level; I had silenced it with `hands_lr.shot()` and a declared cut (removed 13 Dec) | the canon's own order: `quiet` while the arm travels, `point` only on arrival, `quiet` again on the way down (v8 `quiet` has no thumb to jump). No gate exception |
| 0.1c | Don | R | hanging | `quiet` | ? | still |
| 5.4 (0:06-0:10) | Don | both | hanging while he brags | `quiet` x2 | OK at 405 px | full-size still |
| 5.4 | Mom | both | fists on the hips | `fist` x2, elbows out (v1's pick, 27 Nov) | OK at 405 px | full-size still |
| 5.4 | robot | front | holds a clip | gripper | ? | still |
| 6.1 (0:10) | Pam | R | holds the minutes up | `sheet_hold` (`canon_hands.sheet_hold` through `da_minutes`): the four fingers over the sheet's front, the sheet on along the forearm | a hand at the sheet's bottom corner, the sheet above it, drawn over the hand | 14 Dec: the sheet up along her raised forearm, her fingers on its lower corner |
| 6.1 | Pam | L | hanging | `quiet` | OK at 405 px | still |
| 6.1 | Mom | - | behind her counter, no hand in frame | - | - | - |
| 6.2 (0:12) | Pam | R | hands the minutes to Don | `sheet_hold` (`canon_hands.sheet_hold` through `da_minutes`): the four fingers over the sheet's front, the sheet on along the forearm | sheet over Don's shoulder, her hand under it | 14 Dec: with 6.1 |
| 6.2 | Don | both | hanging | `quiet` x2 | ? | still |
| 6.3 (0:13) insert | Pam | R | the minutes in her hand, close | `sheet_hold` (`canon_hands.sheet_hold` through `da_minutes`): the four fingers over the sheet's front, the sheet on along the forearm, drawn at 1/2.6 and scaled (the insert's line weight), the sleeve with the wrist | a fist stuck on the sheet's bottom edge | 14 Dec |
| 6.4 (0:14-0:16) | Pam | R | holds the minutes out to Don while he decorates her | `sheet_hold` (`canon_hands.sheet_hold` through `da_minutes`): the four fingers over the sheet's front, the sheet on along the forearm | the sheet hung on his chest, no hand on it (v1 of this page had it in Don's hands: it is in hers) | 14 Dec |
| 6.4 | Pam | R | pins the star badge on him | `pinch` `grip` on the badge | ? | still |
| 6.4 | Pam | L | hanging | `quiet` | OK at 405 px | still |
| 6.5, 6.7 (0:17, 0:20) | Pam | L / R | hanging, then one hand to her own badge | `quiet` x2 -> `pinch` on the badge's edge | 0:20: a hand covers the badge's end, elbow far out | still; `arm_ik` low elbow (a hand on its own body may fold to 40 deg) |
| 6.6 (0:18) | Client | R | grips the rolled plan | `wrap_palm` through `canon_hands.grip`: "back" before the roll, "front" after it, the forearm square to the roll, the elbow in frame, the arm out of his sleeve | canon fist over the old forearm and oval (a hand drawn twice), the forearm rises from the desk, the glass shade over the skin | redraw from the shoulder; old arm and oval removed; shade under the hand |
| 6.6 | Client | L | the roll's other end | out of frame behind the blind cord, or `wrap_palm` if it shows | not visible | decide at the still (the canon: two hands on one stick at the chest read "crowded") |
| 6.6b (0:19) | Father | - | behind the mug, no hand in frame | - | - | - |
| 6.8 (0:21-0:23) | Don | R | holds the minutes the whole shot: low at his front (his other hand pokes the holes, `pinch`, as v21), out to her, onto her face | `sheet_hold` (`canon_hands.sheet_hold` through `da_minutes`): the four fingers over the sheet's front, the sheet on along the forearm | his `pinch` on the top corner, then Pam's hand 30 px from the sheet at her face | 14 Dec (Tomas /grill-me: Don holds, the hand-over is the cut; Pam's hands hang) |
| 6.8 | Don | L | hanging | `quiet` | ? | still |
| 6.8 | Pam | both | hanging | `quiet` x2 | OK at 405 px | still |
| 6.8b (0:24) | Don | R | the mask held on Pam's face, 6.8's last pose in 6.8's camera; her eyes move in the holes | `sheet_hold` (`canon_hands.sheet_hold` through `da_minutes`): the four fingers over the sheet's front, the sheet on along the forearm | the sheet covered her face with no hand on it | 14 Dec |
| 7.2 (0:24-0:27) | Pam | R | hanging before and after the insert (the star is put on in 7.2i) | `quiet` | a fist at his cheek; 43 hand drawings in one frame (each hand about ten times, cause not found) | the hand comes off his head; the ten-times drawing found and reported first |
| 7.2i (new, about 0.5 s; Tomas 13 Dec: "A") | Pam | R | two fingertips press the star onto his bowed head, close; Pam out of frame | `press_two` (`hands_v11_press.press_from_left`; animator's copy `on10_press`), the hand from the left edge, drawn after the star, both pads on its near third, in the shot's own scale | new | still `da_15b_7_2i_press_still_v1.png`; a full put-on in the medium shot is out of her reach (uptimez `hands_v12_put_on.keys`: 41 px short, elbow 152 deg) |
| 7.2 | Pam | L | the mask lowered, hanging from her hand at her side (her own face is too near her own shoulder for the row) | `sheet_hold` (`canon_hands.sheet_hold` through `da_minutes`): the four fingers over the sheet's front, the sheet on along the forearm | the sheet had no hand | 14 Dec |
| 7.2 | Don | both | bowing | `quiet` x2, apart (two hands near each other read as a handshake) | 0:26: both hands together in front of him | still |
| 7.3 (0:27-0:31) | Client | R | fingertip on garage 7 | `point` level, the tip on the plan, his own arm from the shoulder, the watch on that wrist | a separate insert hand on a flat wrist block; with the rig's two hands he has three | insert hand removed; the rig's arm does the job |
| 7.3 | Client | L | resting on the desk | `quiet` | drawn, plus a third hand at the plan's corner | one hand per wrist |
| 7.3 | Pam | both | on the desk at the plan's far edge | `quiet` x2 on the desk top, in front of the plan's edge, wrists showing | her arms pass through the plan, which stands like a board | the plan lies flat on the desk top (inside its edges); hands drawn after it |
| 7.3 | Father | L / R | hanging / his ringed hand | `quiet` / `quiet` (the ring on it) | the hanging hand reads as a stump | still at full size; if `quiet` v8 does not read at this angle, report, do not patch |
| 7.4 (0:31-0:35) | Don | both | raised fists at "I will kill you!" | `fist` x2, elbows below the hands, thumbs toward the head | OK at 405 px | full-size still, `check_arms` |
| 7.4 | robot | front | picks the clip off the floor | gripper | OK at 405 px | still |
| 8.1, 8.1h, 9.1 (0:35-0:42) | Client | both | as 7.3 | `point` / `quiet` | as 7.3: three hands, the plan over the desk's front edge | one pose for the whole desk scene, drawn once, used by all four shots |
| 8.1h (0:37-0:40) | Pam | R | her mug, by its handle | `handle_grip` v5b (`hands_v4.handle_grip_v5b`, "back" / the mug / "front"), in the hand's coordinates, one arm from the shoulder, low elbow | palm and fingers apart from the forearm; the elbow broken; at 0:38 the hand hangs beside the mug and a sleeve corner sticks out behind the plan | **pick at the still: A the mug held at her chest by the handle, one pose for the whole line; B the mug on the desk, her hand on its handle** |
| 8.1h | Pam | L | on the desk | `quiet` | behind the plan | drawn after the plan |
| 8.1, 8.1h, 9.1 | Father | both | as 7.3 | `quiet` x2 | as 7.3 | with 7.3 |
| 8.1, 8.1h, 9.1 | Sofia | both | her notes in two hands | `board_two` (`hands_v4.board_two` after `setup()`: a left and a right `clutch` at the upper corners, the board narrower than the forearms are apart) | two fists on top of the page | full-size still |
| 8.1, 9.1 (window) | Don, robot | - | small, behind the glass | `quiet`; gripper | about 4 px | no change |

## New jobs (no row in the canon)

None: 7.2's put-on is the canon's `press_two` in an insert (13 Dec).

## Order of work (each one: "Keiciu: X. Visa kita lieka.", a still at full size and 270 px, old beside new, wait for "tinka")

1. 6.6 the Client's fist on the roll (0:18)
2. the desk pose for 7.3 / 8.1 / 8.1h / 9.1: the plan flat, the Client's two hands (0:29, 0:31, 0:37)
3. Pam at the desk, then her mug (0:29, 0:37, 0:38)
4. 7.2: the cause of the ten-times drawing, reported first
5. the minutes: 6.1, 6.2, 6.3, 6.4, 6.8, 6.8b, 7.2: ONE hold, `sheet_hold` through `src/da_minutes.py` (14 Dec, Tomas: "ar gali būti pas tą patį žmogų skirtingi pinch?"; approved as a set: `da_15b_minutes_one_hold_v2.png`). The sheet follows the hand; `da_hold_gate` checks it (v8 failed it in all seven)
6. 0.1c the pointing arm: done 14 Dec (`da15_canon_shots.s01cc`): `quiet` while the arm travels, `point` while the forearm is above level, `quiet` as it falls; the thumb's side changes only in the drawing where the hand changes job. 141 frames, gate pass, no exception. Still: `da_15b_0_1c_point_still_v1.png`, strip: `da_15b_strip_0_1c_10fps.png`. Sofía's notes (8.1, 8.1h): looked at full size, a `clutch` over the page's top edge, the wrist showing; nothing to change (9.1: she is not in the frame)
7. full-size stills of the rows marked "?"

Two failed tries at one spot: stop, options with pictures.

## Found on the way, not touched

- `tools/canon_sync.py` fails on animator `main` itself: `docs/rules-hands-and-phones.md` there has a Hoodyz line the
  canon lacks and lacks the canon's `press_two` row (uptimez `4ad7477`; `canon.lock` is at `35776b6`). The eleven
  code files match. The page is fixed in uptimez and pulled, not edited here.
