# Raises for Everyone v5: plan (M1 + joke A), with no regressions

Tomas, 13 Dec: "migrate M1", joke A. Canon: DITreneris/uptimez main (`0ff0e5f`), hands edition `2026-12-11b`
(quiet v8 + the tapered arm). Working branch: `uptimez-raises-v5` (animator). Nothing is committed before his "tinka".

**Changing:** frame 0–2.6 s becomes joke A (the slap launches a turkey leg, Don catches it without looking); every
human hand in the film is drawn by the canon (`canon_hands`, through one `tg_canon.py`); the later rig fixes are
carried back (Pam's arms drawn once, Sofía's arm through `kit.arm`). **Everything else stays:** story, lines, voices,
timing after 2.6 s, set, costumes (tg v2 sheets), bubble look, camera moves of v4, cover.

---

## 1. The regression contract (what must not move)

| What | Why it is at risk | How we know it did not move |
|---|---|---|
| **v4 itself** (`tg_anim4.py`, `uptimez_tg_anim_v4.mp4`) | v5 imports the same modules and patches them at runtime | baseline frames of `tg_anim4` rebuilt after v5 exists: md5 identical (checked 13 Dec: a fresh render of frame 360 matches the encoded v4 to a mean of 2.3/255, i.e. compression only, so the baseline is the shipped film) |
| **Every film that imports the TG rigs.** `don_tg`, `pam_tg`, `sofia_tg`, `robot_tg` are the base of: Mandatory Fun (`don_mf`, `pam_mf`, `sofia_mf`, `robot_mf`), Secret Santa (`don_ss`, `sofia_ss`, `ss_set`), The Best Candidate (`don_bc*`, `bc_set*`), Daddy's Home (`dh_anim6`), Office Noir (`pam_on*`, `sofia_on*`, `robot_on3*`), Christmas v2 (`pam_xmas3*`), episode 16 (`rv_layouts`) and all their character sheets | one edited line in a TG rig redraws eight approved films | **those files are never edited** (section 3), and the harness renders a fixed frame set of each film's live module before and after: md5 identical |
| **Global state** (`kit.HAND`, `kit.ARM_POSES`, `kit.arm`, `kit.rough_*`, `hands_ps.STRICT`, the rigs' module functions) | `mf_canon` / `tg_anim4` swap module attributes; a leak changes the next film drawn in the same process | leak test: baseline set rendered (a) cold, (b) after `tg_canon.enable(); disable()`, (c) after importing `tg_anim5` and drawing one frame: all three identical. Plant: a deliberately leaked `kit.HAND` must make it fail |
| **The canon copies** (`canon_hands.py`, `hands_*.py`, `arm_taper.py`, `canon_picture.py`, rules page) | an agent "fixing" a hand in animator | `python3 tools/canon_sync.py` exit 0 (plant: `--plant` must catch) |
| **Approved editions** | a film silently moved to a newer edition | every existing caller still pinned `"2026-12-10"`; only `tg_canon` asks for `"2026-12-11b"`, by name, not `CURRENT` |
| **The cover** `tg_thumbnail.png` | `thumb_tg.py` imports the rigs | rebuilt with tg_canon off: md5 identical. (A v5 cover is a separate decision.) |

## 2. Step 0: the harness, before any drawing — `src/tg5_regress.py`

1. `baseline` writes `raises-for-everyone/regress/baseline.json`: md5 of
   - `tg_anim4`: frame 0, the middle frame of each of its 20 panels, the last frame, and the seam pair (last, 0) — 23 frames;
   - for each film above: its README-current module, 6 frames spread over the film (the list of modules is written into the JSON by name, and the script refuses to run if one is missing);
   - the 8 TG/MF character sheets and `thumb_tg`.
2. `check` re-renders the same set and compares; runs the leak test (a/b/c above); exits 1 on any difference and prints the frame and module.
3. `--plant` leaks `kit.HAND` and edits one pixel path in a copy: must exit 1. A check that has not failed on a plant does not count.
4. Also run, every time: `canon_sync.py`, `canon_enforce.py`, `canon_hands.py`, `canon_picture.py` self-tests.
5. Each later step ends with `tg5_regress.py check` green. Red = stop and report, no patching past it.

**Stop 0:** the baseline report (module list, frame count, plant failing) to Tomas.

## 3. Code layout: new files only

| New | Does |
|---|---|
| `src/tg_canon.py` | enters through `canon_enforce.setup(edition="2026-12-11b")` (STRICT on: a draw outside the canon is refused, per uptimez/CLAUDE.md 4); `enable()` / `disable()`, the `mf_canon` pattern (reused, named): wraps `don_tg.don`, `pam_tg.pam`, `sofia_tg.sofia` so each call draws inside `canon_hands.people(jobs)` with the shot's rows from the hand-jobs table; `_skip_skin_balls` for the rig balls (Don's fist over the bone, Pam's form corners, Sofía's own hand); Pam's arms drawn once (`pam_mf`'s 10 Dec fix, reused, not rewritten); Sofía's arm routed to `kit.arm` with her TG sleeve as a costume layer (`mf_canon.enable_batch2`'s approach); `tapping_finger` replaced by `point_t`. Everything restored by `disable()` |
| `src/tg_anim5.py` | v4 unchanged underneath (wraps `tg_anim4.PANELS`): replaces `cold` + `s1` (0–2.6 s) with the joke-A shot; switches `tg_canon` on around every panel; carries the leg count (A takes one leg at 0.15 s, the tear at 17 s takes the second) |
| `src/tg_props5.py` | the turkey with 0 legs (`tg_set.turkey` cannot draw it: its left leg is always there) and the flying leg's arc (reuses `don_tg.turkey_leg`) |
| `src/sound_tg_v5.py` | `tg_mix_v3.wav` unchanged + a pop on the leg and a soft catch, on A's frames; the slap stays at 0.10 s |
| `raises-for-everyone/tg-hand-jobs-v1.md` | the hand table (section 4) |
| `build.sh tg5` | a new target; `tg`, `tg_v1` untouched |

Never edited: `don_tg.py`, `pam_tg.py`, `sofia_tg.py`, `robot_tg.py`, `tg_sb.py`, `tg_set.py`, `tg_anim*.py`, `sound_tg*.py`, `kit.py`, `hands_ps.py`, any canon copy, any `*_mf.py`.

## 4. Hand jobs (to become `tg-hand-jobs-v1.md`; rows from uptimez `docs/rules-hands-and-phones.md`)

| Shot (v4 time) | Who | Screen-left | Screen-right | Row | Note |
|---|---|---|---|---|---|
| A 0.0–2.6 (new) | Don | open hand up → `palm` flat on the form | `quiet` → `palm` (reach) → `fist` round the bone | `palm` v6, `fist` v6 | taking: reach open, the leg inside the hand before it moves (rule "Taking and letting go") |
| s2 2.6–3.9 | form insert | — | — | none | no hand (v4 has none) |
| s3 3.9–7.0, s4b, s5, s7 | Pam, form at her chest | `clutch` | `clutch` | `board_two` | rule: a sheet that hides the wrists reads glued → form narrower than her forearms are apart (measured) |
| s3 | Sofía | `quiet` | `quiet` | `quiet` v8 | |
| s4 7.0–8.8 | Don laughing (hand on belly, hand up) | `palm` on own belly? | `quiet` | ⚠ check | the belly palm is not a row ("bt+74 read as full after a meal" — here that is the joke): silhouette test only if it reads wrong |
| s6 11.2–12.2 | Don taps the form | `quiet` | `point_t` | `point_t` | the overlay finger off |
| s8a 17.0–18.6 | Don tears the 2nd leg | `fist` | `fist` | `fist` v6 | the arm gate decides if the turkey must move out (open decision 3) |
| s8b–s8d, s10c | Don with the leg / bite | `quiet` | `fist` round the bone | `fist` v6 | bottle row: object along the forearm |
| s9 23.05–26.85 | Pam pats her bob | `quiet` | **no row** | NEW | silhouette ×3, two cold viewers, before code (rule 0.2). Secret Santa's palm-on-head misread 3× — keep a fallback ready |
| s10a 26.85–28.35 | Don "HR. Back me up." | `fist` on hip | `thumb` over the shoulder | `fist`, `thumb` | |
| s10b, s11 | Don, leg over the verdict / sliding the form | `palm` flat on the form | `fist` round the bone | `palm`, `fist` | |
| s5, s8b | Sofía "correct" | `quiet` | `palm` | `palm` v6 | |
| s11b 34.6–36.6 | robot's pen hand | — | its own | robot | not routed (as Mandatory Fun) |
| everyone at rest | | `quiet` | `quiet` | `quiet` v8 | |

Every shot declares its rows; `canon_hands.shot(label, jobs=n)` counts them.

## 5. Steps and stops

| # | Step | Output | Gates | Stop |
|---|---|---|---|---|
| 0 | harness + baseline | report | plant fails, all green | **Tomas: baseline OK** |
| 1 | hand-jobs table | `tg-hand-jobs-v1.md` | every row exists or is marked NEW | **Tomas: table OK** |
| 2 | rigs on the canon, no film yet | one sheet: Don, Pam, Sofía in every pose the film uses, before/after, full size + 270 px | `canon_picture.check` (0 skin balls), `hands_lr.check`, `check_arms`, one hand per wrist counted on the picture; harness green | **Tomas: "tinka"** |
| 3 | Pam's hair pat (NEW row) | 3 black silhouettes at 270 px, 2 cold viewers | both read "fixing her hair for him" | **Tomas picks**, row added in uptimez first, then `canon_sync --pull` |
| 3b | lessons for A's non-hand topics (a prop in flight, a catch, the loop seam, a slap's physics): grep `docs/lessons.md`, write `raises-tg5-props-lessons-v1.md` with line numbers (uptimez/CLAUDE.md, "Before writing any code" 1) | the file | — | **Tomas reads** |
| 4 | prop sheet: turkey 2 → 1 → 0 legs, the flying leg | sheet (thing, black silhouette, in the shot full + 270) | — | **Tomas: sheet OK** |
| 5 | joke A pose board | 6 key stills (0.0, 0.12, 0.45, 0.85, 0.95, 2.4) | the frame check: every character a head, two arms, two hands; nothing cut at the edge; no bubble on a face; dead zones | **Tomas: "tinka"**, then a 10 fps strip of A |
| 6 | the whole film, stills | v4 vs v5 side by side, one frame per panel (20), full + 270 | all of the above + seam pair + harness | **Tomas: "tinka"** |
| 7 | sound | `tg_mix_v5.wav` | −14 to −16 LUFS, ≤ −1 dBTP on the AAC; speech of "Raises for everyone! Sign here." checked inside the mix | — |
| 7b | arms check before the rough cut (CLAUDE.md 4b) | the hands sheet + two cold viewers on arms | ELBOW, FOLD, STRAIGHT, TUCK on every drawing; exceptions only by `arms_ok("why")` | — |
| 8 | 540 render | `uptimez_tg_anim_v5.mp4` | G4 cold mute test (2 fresh subagents, frames only): 4/5 beats, and the 0:01 joke named | **Tomas reviews** |
| 9 | 1080 + G5 QA + README row (v5 beside v4; v4 stays current until he says) | `_1080.mp4` | format, loudness, seam, text safe area | **Tomas: final** |
| 10 | commit on `uptimez-raises-v5`, push, PR | | harness green in the PR | merge only on his word |

Rules on the way: two failed tries at the same spot → stop and show options with pictures; a question from Tomas is
answered, not acted on; no render without the stills approved; gate counts are not the argument, the frames are.

## 6. Open decisions (ask before the step that needs them)

1. **The loop seam** (step 5): at the end the turkey has no legs, frame 0 has two. Recommended: it is simply whole again
   (First Search's healed portrait precedent). Alternative: the last shot shows its own reset.
2. **The bubble in shot A** (step 5): recommended: the film's own drawer and look (one look inside one film), placed by
   the current rules (box beside the face, short tail to the cheek at mouth height). The series look (`speech.draw`)
   would make this one bubble differ from the other 14.
3. **The arms the canon gate fails** (step 2): with the canon arm on, s8b/s8c "You failed" and s11 (arm straight out
   holding the leg) and s8a (the tear, forearms meeting at the chest) will likely fail STRAIGHT / FOLD / TUCK.
   Recommended: fix only those three by moving the target (bend ≥ 20°, the turkey further out), nothing else restaged.
4. **The cover** (after step 9): it shows the turkey leg over the verdict with old hands. Keep, or redraw with the canon fist.

## 7. Risks

| Risk | Guard |
|---|---|
| A canon hand on top of a rig ball (Mandatory Fun v5's fault) | `canon_picture.check` on every still; its plant (kit ball) must fail |
| Pam two hands per wrist (her arms drawn twice) | `pam_mf`'s once-only fix reused; hands counted on the picture, not by name |
| Three hands systems (Mandatory Fun v5's fault) | one `tg_canon.enable()` for all three rigs, one edition |
| A thumb down on a raised arm (Pam's pat, Don's thumb) | anatomy rule: elbow below the hand → thumb up; never silenced |
| The leg count wrong in some shot (2 legs after the catch) | the turkey's legs come from one function of time in `tg_anim5`; asserted on the 20 panel frames |
| The v4 camera wraps (`tg_anim4.cam`) patch `kit.rough_*` and `sb.xb.speech` per panel while `tg_canon` patches the rigs | order fixed: `tg_canon` inside `cam`; the leak test covers both |
| Timing drift breaks the mix | panel boundaries after 2.6 s asserted equal to v4's |
