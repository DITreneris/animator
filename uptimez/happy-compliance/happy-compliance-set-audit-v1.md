# Happy Compliance v12: set audit v1 and triage (stage 2)

The set auditor (a fresh read-only subagent, plan section 10) checked set sheet v1, plan v1 and props v1 against
`the-blueprint/set-16x9.md`, `CANON.md`, the team line-up and the plan's rules, 14 Dec 2026. This page triages its
25 points. The sheets now on disk are **v1b**: every point marked fixed was redrawn and re-measured by
`src/hc_layout_check.py` (all clear; its plant, Sofía moved under the rail, fails as it must).

## Triage

| # | Finding | Severity | Verdict | What was done (v1b) |
|---|---|---|---|---|
| 3 | FILES cabinet removed to make room for the tree; set-16x9 forbids moving it, and the plan's own rule says the mark moves, not the locked piece | FAIL | **OK, my fault** | Cabinet back at 540 (feet 408). The tree moved instead, to the free wall between the ficus (to 227) and the logo: x 273 |
| 4 | Cabinet box drawn at the wrong x on the plan | WARN | OK | Plan v1b draws it at 540-597 |
| 5 | The plan's table of marks was not redrawn | WARN | OK | Plan section 5 stage 2 step 5 now lists the v1b marks |
| 13, 23 | Bunting cut by the S2 frame; letters ~4 px at 270 | FAIL | Partly fixed | Bunting whole in S2 (x 98-504) and two words ("MERRY CHRISTMAS"), letters about 7-8 px at 270: still under the legible size. **Decision for Tomas** (below) |
| 15 | Pam and Sofía overlap on one floor line (S2, S3) | FAIL | OK | 105 apart (383 / 488): 0 px overlap |
| 19 | S6: tree cut and under the rail; robot in front of the tree | FAIL | OK | S6 split. **S6a**: the robot left of the tree, the tree whole, out of the rail (P2). **S6b**: Sofía's baubles (P3); the tree there is dressing behind the robot (decision below) |
| 20 | S7: Don's face under the rail | FAIL | OK | Don 592, camera left 451: his face ends at x 449 |
| 21 | Pam's throw mark in front of the tree | WARN | OK | No throw mark: Pam throws from her own mark, Don 104 to her right (S7) |
| 24 | Pam crosses Sofía's line to reach her throw mark | WARN | OK | Gone with 21 |
| 10 | Robot's height a placeholder (0.95 of Sofía) | WARN | OK | Taken from the approved film: v11 draws the robot and Don at one scale (348 / 355), so 0.98 of Don on the same line. Stage 3 confirms it on the line-up |
| 12 | S1: the bauble sits at Don's head, not "left of him" | WARN | Agree, kept | Wanted: the 0:01 bar slaps the bauble right by his head (D3 A). Caption corrected |
| 14 | S2: tree in the rail; figures small | WARN | OK / disagree | Tree out of the rail (x 18-176). Figures at 29 % in the one wide are the x1.5 size picked for Day One v4 (faces about 10 % of the height, lesson 191) |
| 16 | S4: no lead room for Don's look | WARN | OK | S4 is now Pam + Don: he looks left past her; her reaction is in frame |
| 17, 22 | Robot's arm or body in the rail (S5, S8) | WARN | Kept | Faces only are a fault there; the robot's face is clear in both (the check measures it) |
| 6 | The front door's blind with two cords is Pick a Side's (episode 14) | WARN | **Decision for Tomas** | It is part of the locked room (lock v2). Kept as drawn until he decides |
| 9 | Pam = Sofía measured to the top of the costume | WARN | Stage 3 | The line-up at stage 3 levels the heads, not the costume tops |
| 2 | Christmas pieces drawn in `hc_room`, not yet as the canon switch | WARN | As planned | The canon switch (`bp_set.XMAS`) is made only after Tomas approves the set sheet (plan stage 2 step 3) |
| 1, 7, 8, 11, 18, 25 | Episode-6 state declared; sizes; door and tree; S6 faces clear; the scan | OK | — | — |

## What correlates

1. **The room is tight at these sizes.** In a x2.5 two-shot the right-hand face must end at the button rail and the
   left-hand body must start at the margin: two faces at most ~105 room units apart, and never closer than ~80.
   Solved as a linear programme over all nine setups (`src/hc_layout_solve.py`), the best layout has **0.5 room
   units (about 1 px) of slack**. Any arm out or step in stage 3 or 5 will break a shot. This is the cause behind
   findings 15, 19 and 20.
2. **The tree is both set dressing and a story prop.** Most findings about it (13, 14, 19, 21) came from asking it to
   be whole or out in every frame. v1b treats it as a story prop only where it carries a beat (S2, S6a, S8).
3. **One fault was mine against my own rule:** removing a locked piece (3). Reverted.

## Decisions for Tomas (stop 2)

1. **Bunting text:** "MERRY CHRISTMAS" is not readable at 270 px. A) "MERRY XMAS" (letters about 11 px at 270);
   B) keep "MERRY CHRISTMAS" as decoration, not counted as a sign; C) drop the bunting.
2. **The front door's blind** (Pick a Side's, with the robot's cord): A) keep it (it is in the locked room);
   B) raised with Don's cord only; C) no blind in episode 6.
3. **The tight layout:** A) keep the Day One sizes (D6 A) and re-solve each shot's camera at stage 5 when poses
   change; B) the Blueprint's home scales (D6 B: people about 13 % smaller, so about 10 units of slack per shot);
   C) allow one size between x2.5 and x1.5 (x2.2) for the two-shots.
4. **The tree:** 157 units tall (a little under Sofía, 183) and set dressing where it carries no beat (it may be cut
   by the frame in S6b). OK, or keep it whole everywhere (then S6b needs another camera).

## Tomas's picks at stop 2 (14 Dec)

1. Layout: **A**, keep the Day One sizes (D6 A); each shot's camera is re-solved at stage 5 when poses change.
2. Bunting: **A**, "MERRY XMAS" (drawn: `hc_room.BUNTING`, 300-528; letters about 10 px at 270).
3. Front door blind: **A**, kept as in the locked room.
4. Tree: **A**, as drawn (157 tall; a story prop in S2, S6a, S8; dressing elsewhere).

## Outside review 2 (pasted 14 Dec, "7/10, polish not redesign") and the polish round

Triaged in chat (OK / partial / disagree); Tomas: "proceed" on fixing the three causes. Done, sheets **v2**:

1. **Dressing redrawn at the room's scale** (`hc_room.py`, `DRESSING_V2`): lights in two runs that keep the logo clear,
   dark sockets and a faint glow of each bulb's own colour; bunting as cloth pennants, flags wider, letters in the
   upper half at the v1c size (kept for 270 px, Tomas's pick), a thin outline, each flag at its own small angle, and
   hung at y 128 between the logo and the tree; the garland in two layers of varied sprigs on two nails; the door
   bauble about 20 % bigger on a red ribbon with a bow; the tree v11's drawing (geometry unchanged: Tomas's call)
   standing on the room's contact shadows, the presents too. v1 is kept behind the switch.
2. **The CENSORED bar is one physical prop in two sizes** (as v11 used it: it sticks, falls, rides on Don): the hero
   52 x 15 (the door, Sofía's baubles, Don), and on the tree the same bar at 0.62 of it, the word kept.
3. **Cameras re-solved:** S2 now holds the tree, the women and the bunting with the logo out (cy 383: wall above
   the heads down from 42 % to about 24 % of the frame); S4 and S7 lifted (cy 364) so the bunting is wholly out.
   `hc_layout_check.py` clear (it now also fails a sign or the bunting partly in a frame that does not hold it).
4. **270 px sheet** of every setup under the app mock: `hc_setups_270_v2.png`.
5. **S6b cannot be cleared by the camera** (pinned by Pam on the right and the robot on the left, about 3 units
   short). Two options drawn in `hc_s6b_options_v1.png`: A as now (the robot covers half the barred tree, faces
   clear); B x3.5 on Sofía, the robot at its tree mark out of frame and only its arm crossing in (needs a new robot
   arm job at stage 3). **Decision for Tomas.**
