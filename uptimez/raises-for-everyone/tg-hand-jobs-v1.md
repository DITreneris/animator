# Raises for Everyone v5: hand jobs (13 Dec 2026)

Plan: `tg-v5-plan.md`, step 1. Canon: DITreneris/uptimez `docs/rules-hands-and-phones.md` (main `0ff0e5f`), edition
`2026-12-11b` (quiet v8, the tapered arm), entered through `canon_enforce.setup(edition="2026-12-11b")` in
`src/tg_canon.py`. Every human hand is the rig's own, at the end of its own arm, drawn by the function the row names;
no skin ball and no overlay finger anywhere. The robot keeps its own grippers and the steel pen hand (not a person, as in
Mandatory Fun). Taken from the poses each shot actually calls in `tg_sb.py` / `don_tg.py` / `pam_tg.py` / `sofia_tg.py`.

## Rig balls and overlays that go (switched off by `tg_canon`, never by editing the rig)

| Where | What it draws now | Replaced by |
|---|---|---|
| `tg_sb.s1` l.151 | a 10 px skin ball "the hand over the edge" | the rig's own canon hand (shot A replaces s1's opening anyway) |
| `tg_sb.s6` l.257–258 | a skin ball + `don_tg.tapping_finger` (a second finger over the hand) | `point_t` at the end of Don's arm |
| `don_tg.don` l.312 | a 10.5 px skin ball "fist over the bone" whenever he holds the leg | `fist` round the bone: the leg drawn first, the fist over it (one hand, two passes) |
| `pam_tg.form_held` | skin balls at the form's corners | `board_two` (`clutch` ×2) |
| `pam_tg.pam` l.206 | her arms drawn a second time on top | drawn once (`pam_mf`'s 10 Dec fix, reused) |
| `sofia_tg` → `sofia_v4._arm` | her own arm with its own hand | `kit.arm` + the canon hand, her TG sleeve as a costume layer (`mf_canon.enable_batch2`'s way) |
| kit's default hand (all three rigs) | `kit.arm`'s ball hand | `kit.HAND` = `hands_ps.hand` inside `canon_hands.people(jobs)` |

## The table

Screen-left / screen-right are the character's hands as seen on screen. "leg" = the turkey leg prop (`don_tg.turkey_leg`).

| Shot (v4 time) | Who | Pose | Screen-left | Screen-right | Rows | Note |
|---|---|---|---|---|---|---|
| **A** 0.00–2.60 (new, replaces `cold` + `s1`) | Don | new key poses | `quiet` → `palm` (reach) → `fist` round the leg (the catch) | `palm` raised → `palm` flat on the form (the slap) | `palm` v6, `fist` v6, `quiet` v8 | the catch by "Taking and letting go": open hand, then the leg inside the hand before it moves. Elbows low. Key poses at stop 5 |
| A | Pam, Sofía (seated, background) | stand | `quiet` | `quiet` | `quiet` | |
| s3 3.9–7.0, s7 12.2–17.0 | Pam | `POSE_READ` (form at her chest) | `clutch` | `clutch` | `board_two` | the canon: a sheet that hides the wrists reads glued → the form narrower than her forearms are apart, wrists visible (measured on the sheet) |
| s7 (after 13.0) | Pam | `POSE_PUSH` (pushes the form back) | `quiet` | `palm` flat on the form | `palm`, `quiet` | |
| s3 | Sofía | `aside` (hands low in front) | `quiet` | `quiet` | `quiet` | |
| s4 7.0–8.8 | Don laughing | `POSE_LAUGH` | `palm` on his belly | `palm` up (about to slap the table) | `palm` | ⚠ the palm row is mid-chest; the canon notes bt+74 (belly) reads "full after a meal". For a laugh that may be right; judged on the step-2 sheet at 270 px. If it misreads: the hand moves up to the chest row, no new row |
| s4b, s8d, s10c | Sofía reaction inserts | stand | `quiet` | `quiet` | `quiet` | mostly below frame; drawn anyway |
| s6 11.2–12.2 | Don taps the form | `POSE_TAP_DOWN` | `quiet` | `point_t` on the form | `point_t` | the canon: a point aimed down grows a second finger; `point_t` has none |
| s8a 17.0–18.6 | Don tears the second leg | `POSE_TEAR` | `fist` | `fist` round the leg | `fist` v6 | forearms meet at the chest: the arm gate will decide (plan decision 3: the turkey further out, bend in the corridor) |
| s8a, s8c | Don, the leg as a gavel | `POSE_POINT` | `quiet` | `fist` round the leg | `fist` | the arm straight out level = STRAIGHT fault → bend ≥ 20°, elbow low (decision 3) |
| s8b 18.6–20.45 | Sofía "She refused." | `correct` | `quiet` | `palm` toward Don | `palm` v6 | |
| s8c 20.45–22.25, s10b | Don bites | `POSE_BITE` | `quiet` | `fist` round the leg at his mouth | `fist` | bottle row: the object along the forearm |
| s9 22.75–23.8 | Pam rises, a soft look at Don | `stand` | `quiet` | `quiet` | v8 | **13 Dec, B (Tomas "good"):** no hand gesture. The hair pat is cut: silhouettes 4/4 read "scratching her head, oops" / "on the phone" (after the thumb fix too). The tug at the hem read as gripping the table edge in CAM9, the front edges at the chest as clasped fists (two tries, `regress/tg5_s9_options.png`). The soft face and blush carry the beat; checked in the 10 fps strip by cold viewers. `src/tg_s9_5.py` |
| s9 | Pam | ~~`POSE_TUG`~~ | — | — | — | cut with the primp (B) |
| s10a 26.85–28.35 | Don "HR. Back me up." | `POSE_BACKME` | `fist` on the hip, holding the leg | `thumb` back over his shoulder | `fist`, `thumb` | the leg is in the hip hand (`leg=(1, 100, 0)`): the fist round the bone at the hip, elbow out (the canon's akimbo) |
| s10b 28.35–30.45 | Don freezes mid-bite | `POSE_FREEZE_BITE` | `quiet` | `fist` round the leg | `fist` | |
| s11 30.95–34.6, collapse | Don slumped | `POSE_SLUMP` | `quiet` | `fist`, the leg hanging | `fist` | |
| s11 | Don blocks the verdict, slides the form | `POSE_BLOCK` | `palm` flat on the form, sliding | `fist` round the leg over the robot's screen | `palm`, `fist` | the leg arm straight out → STRAIGHT (decision 3) |
| s11b 34.6–36.6 | the robot signs | — | — | its steel hand with the pen | robot | not routed |
| everywhere | the robot | — | grippers | grippers | robot | not routed |

## The gate per shot

Each shot declares its rows to `canon_hands.shot(label, jobs=n)` (the left-right check and the count). Every still
goes through `canon_picture.check` (skin-coloured shapes of a hand's size inside a person's reach that touch no canon
hand fail; its plant puts kit's ball back), `hands_lr.check()` and `hands_lr.check_arms()` (ELBOW, FOLD, TUCK), and
`canon_hands.arm_check` where a figure drew two arms. Names in this table are not the pass; the pictures are.
