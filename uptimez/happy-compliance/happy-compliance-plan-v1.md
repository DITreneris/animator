# Happy Compliance v12: plan and process

Tomas, 14 Dec 2026: "reopen film, we need to improve our new room, our kadruotė, shots, jokes and all left."
This page is the process. Work moves down it one stage at a time; a stage starts only when the stage before it
has Tomas's word in the status table. If this page and a canon page disagree, the canon page wins.

- **Film:** UptimeZ episode 6, *Happy Compliance* (Christmas Eve). Current release: `uptimez_xmas_anim_v11.mp4` (32.9 s, 540×960).
- **Canon:** `DITreneris/uptimez` main `09218a9` (14 Dec). Hands edition `2026-12-13`, asked for by name, never `CURRENT`.
- **Branches:** animator `uptimez-happy-compliance-v12`; canon `xmas-room` (the Christmas dressing switch only).
- **Why reopened:** the v11 audit of 14 Dec (section 2).

## 0. Status

Filled in as we go. "Word" is Tomas's own word, quoted with the date. No word, no next stage.

| # | Stage | State | Tomas's word |
|---|---|---|---|
| D | Decisions (section 4) | done | all A, picked on the decision cards, 14 Dec 11:2x |
| 0 | Harness, lessons, voices check | done | "proceed", 14 Dec 11:33 |
| 1 | Protect list | done | "proceed", 14 Dec 11:34 |
| 2 | Room: prop sheets, top-down plan, set sheet | done (S6b = B) | "B"; "ok, darom tai, kas nepriestarauja", 14 Dec 12:25 |
| 3 | Cast in the room, hand-jobs table | done (eye line A; Sofía pinch, thumb out) | "uzdarom, einam i 4", 14 Dec 13:22 |
| 4 | The 0:01 joke | done: A1 (the bar falls off its job), motion v2 at 540 | "taip uzdarom", 14 Dec 14:17 |
| 5 | Shot list and board | not started | |
| 6 | Motion strips | not started | |
| 7 | Rough cut 540 with sound | not started | |
| 8 | Master 1080, cover, docs, merge | not started | |

## 1. Changing and staying

**Changing:** the room (the Blueprint office with Christmas dressing), every shot's framing, the 0:01 joke, the
throw and the hit, the ending and the loop, bubbles (the series look), hands (the canon), the sound at the seam,
the cover, the folder's docs.

**Staying:** the story and its order of beats; the ten lines, word for word; the voices (Don `am_onyx`, Sofía
`af_bella`, Pam `bf_emma`, robot `am_echo`), dry; the xmas costumes (Sofía xmas v3, Don xmas v2, Pam xmas v4, the
Santa HR robot v3); length about 33 s; v11 and every older version, kept in the folder as they are.

The ten lines:

| # | Who | Line |
|---|---|---|
| 1 | Don | Sorry. Getting ready for the ball. |
| 2 | Sofía | Eww. |
| 3 | Pam | Eww. |
| 4 | Don | Nice balls. I've got two for you. |
| 5 | Robot | INAPPROPRIATE BALLS DETECTED. |
| 6 | Robot | Violation resolved. |
| 7 | Sofía | Get him. |
| 8 | Pam | Human in the loop. |
| 9 | Sofía | Merry Christmas, Don. |
| 10 | Robot | Happy compliance! |

## 2. What v12 must fix (from the v11 audit)

Each row is closed at the stage named, with the frame as proof.

| # | Fault in v11 | Closed at |
|---|---|---|
| F1 | 0:01 joke is a small label, Don does not react | 4, 6 |
| F2 | Final gag (Don's face, the bar landing) at y 730–900, under the caption | 5 |
| F3 | Burst over the robot's hat and Don's head; tick cut by the frame edge | 5 |
| F4 | Sound fades 34 dB into the seam (`loop_gate` L5) | 7 |
| F5 | Robot stands in front of Sofía while her baubles are censored | 5 |
| F6 | "Merry Christmas, Don." scales in from nothing, tail points off screen | 5 |
| F7 | Signs cut (PARTY by Don's head and bubble; a sign at the wide shot's edge) | 2, 5 |
| F8 | Wide shot: figures 27 % of the frame, Don cut by the edge | 5 |
| F9 | Throw insert: a sleeve with no hand | 3, 5 |
| F10 | Ending: four events in 3.5 s; Don at the tree, then a cut puts him in the doorway | 5, 6 |
| F11 | No 1080 of the current version; cover is v2's | 8 |
| F12 | No film-as-built page, protect list or gate report; 11 stacked build scripts | 1, 8 |

## 3. Rules that hold at every stage

1. A question from Tomas is answered, cause first; no code is touched (work order 1).
2. Before any change, one line: "Keičiu: X. Visa kita lieka." Other faults are reported, not fixed (work order 2).
3. Nothing is rendered as video before his word. A changed drawing is shown as a PNG first.
4. Before any still is sent: the whole frame looked at as a viewer, full size and 270 px, with the checklist
   written under it: every character has a head, two arms, two hands (hidden only behind a named object); nothing
   cut at the frame edge; nothing over a face (work order 4).
5. A gate that fails is a stop. Nothing that fails `speech_gate`, `set_gate`, the canon hand checks or the dead-zone
   check is sent, even with the faults listed. A gate that passes is not the proof; the frame is.
6. Hands: before every hand change, read `docs/rules-hands-and-phones.md` in `DITreneris/uptimez` main and this
   film's hand-jobs table. One hand per wrist, the rig's own. Thumb up on a raised hand with the elbow down. Elbows
   are never broken, no arm folded across its own body.
7. Props, rooms, sizes and holds are looked up in the canon (`CANON.md`, set and character sheets), never invented.
   A new prop, or a known prop in a new state, gets a prop sheet and his approval before it enters a shot.
8. No joke stands on sound. Every beat reads in the picture.
9. How a line is shown (bubble or card) is his decision; ask before changing it.
10. Two failed tries at one spot: stop, bring options with pictures. No third try without his word.
11. Commit only after his "tinka", on the branch. Merge only on his word.
12. This film only. No other film is fixed on the way; a fault seen elsewhere is written into section 9.

## 4. Decisions (stage D)

Recommended option first. Tomas writes the letter; it is copied into the last column and the plan below is
edited to match before stage 0 starts. Where the plan's stages already assume option A, a different pick
changes the stages named.

| # | Decision | A (recommended) | B | C | Pick |
|---|---|---|---|---|---|
| D1 | Build | New scene file in the canon room (`hc_scenes.py`), reusing rigs, costumes, props, voices | A twelfth layer over v11's stack | | A |
| D2 | Don's door | The canon CEO door (x 888): he steps out of his own office mid-shave | The glass front door | Keep a PARTY door as dressing | A |
| D3 | 0:01 joke | The bar flies at his open robe; he snatches it shut, the razor stays stuck in the foam; the bar slaps the door bauble | His razor stroke flicks foam onto Sofía's cap | A twice-bigger bar and a flinch only | A (only A to stills; B and C come back only if A fails its cold viewers) |
| D4 | The throw | One ×2.5 two-shot: Pam throws, the bauble hits Don in the same frame | Keep the insert, with a canon hand | | A |
| D5 | The loop | Last shot is the robot and the tree without Don; the bar peels off and flies toward the door; cut to frame 0 | Don gets up and walks back to his door | | A |
| D6 | Sizes | Heights from the team line-up, scaled by depth (as Day One v4) | The Blueprint's home scales | | A |
| D7 | Wall | Lean: logo, blinds, CEO door; screen, poster, clock, board, camera, certificate off (as Prompt Telephone) | The full wall | | A |
| D8 | Order with Secret Santa v14 | The Christmas switch is built here first; Secret Santa takes it with the tree off | Secret Santa's pieces first, this film takes them | | A |

D3 is only a direction here; the pick itself is made on stills at stage 4.

## 5. The stages

Every stage has the same shape: **Entry** (what must be true to start), **Do**, **Checks** (each tried first on a
planted fault), **Out** (files), **Stop** (what Tomas gets and what his word unlocks), **If it fails**.

### Stage 0. Harness, lessons, voices

**Entry:** stage D filled in.

**Do**
1. Branch `uptimez-happy-compliance-v12` from animator main; confirm main contains the last merged work
   (`git merge-base --is-ancestor`).
2. Regression harness `src/hc_regress.py`, the `tg5_regress.py` pattern (reused, named):
   - `baseline`: md5 of v11 frames (frame 0, the middle of each panel, the last frame, the seam pair), and six
     frames of every film that imports an xmas module. The xmas modules (`xmas_set`, `santa_robot`, `pam_xmas*`,
     `sofia_xmas`, `don_xmas`) are imported by Raises for Everyone, Mandatory Fun, Secret Santa, Office Noir
     (`pam_on*`), Office Noir 4 (`on4_cast*`), The Onboarding (`acts_ob*`) and Daddy's Home (`dh_anim3_v8`); the
     script writes the list by name and refuses to run if one is missing.
   - `check`: re-render and compare; a leak test (baseline cold, after enable/disable, after one v12 frame).
   - `--plant`: a leaked global and one edited pixel must exit 1.
3. `python3 tools/canon_sync.py` (exit 0; `--plant` must catch).
4. Lessons page `happy-compliance-lessons-v1.md`: every rule that applies, with line numbers, from
   `docs/lessons.md` (Openings and loops, line 15; Happy Compliance, 275, 330, 549, 597; the 0:01 joke and the
   loop, 586; loop lessons 285–287) and `docs/rules-loops.md`, `rules-motion.md`, `rules-sound.md`.
5. Voices: confirm the ten takes can be had clean. First try `sound_xmas.py`'s own takes; if Kokoro does not run
   here, cut each line from the existing mix stems; report which. No new recording without his word.

**Checks:** harness green and its plant red; canon sync green.

**Out:** `src/hc_regress.py`, `happy-compliance/regress/baseline.json`, `happy-compliance-lessons-v1.md`.

**Stop 0:** the baseline report (modules, frame count, the plant failing), the lessons page, the voices answer.
His word unlocks stage 1.

**If it fails:** a film that does not rebuild to its own bytes is reported, not fixed (rule 12).

**Never edited in this film:** any `xmas_*.py`, `sofia_xmas*.py`, `don_xmas*.py`, `pam_xmas*.py`, `santa_robot*.py`,
`sound_xmas*.py`, `kit.py`, `hands_ps.py`, any canon copy. v12 lives in new files only (section 6).

### Stage 1. Protect list

**Entry:** stop 0.

**Do:** write the five things that make this episode, into this page (section 7), and the series check G0 against
`STORYLINE.md`: two wants that collide, one mechanism, one iconic image, status moving, the loop.
Draft, for his correction:
1. Don, mid-shave in an open robe, looks at Sofía's two red baubles: "Nice balls. I've got two for you."
2. The robot scans Don, clears him, and censors the tree instead.
3. Sofía's own two baubles get barred while she holds them.
4. "Human in the loop.": Pam drops her cardboard mask down over her eyes (it goes on) and throws.
5. The censored tree with the smug Santa robot: "Happy compliance!"

**Stop 1:** the list. His word (or his edits) unlocks stage 2. From here on, any cut or change is checked against it.

### Stage 2. The room

**Entry:** stop 1.

**Do**
1. Read `the-blueprint/set-16x9.md` and `src/bp_set.py` again, and `pt_room.py` and `day1_bp_room.py` for how a
   9:16 film looks into the room (`view(cx, cy, z)`). Name what is reused.
2. Episode 6 state of the room: no OUR FIRST CLIENT portrait (`SKIP_PORTRAIT`), no Mom, no shredder, no Client.
   Wall per D7.
3. The Christmas dressing as one canon switch (`bp_set.XMAS`, off by default, so every locked still rebuilds
   byte for byte), on the canon branch `xmas-room`. Pieces come from this film's `xmas_set.py`, redrawn only
   where the sheet says so.
4. Prop sheets, one PNG each: the thing, its black silhouette, in a shot at full size and at 270 px.
   - the tree, plain and fully censored;
   - a bauble: plain, censored, in a hand, hanging on the door;
   - the CENSORED bar (its size fixed here: the word readable at 270 px);
   - the garland and the bunting;
   - Don's razor and foam; Pam's cardboard mask.
5. Top-down plan `hc_plan_v1.png`: marks and floor lines. v1b (after the set audit, solved by
   `src/hc_layout_solve.py`; world units, 960×540):

   | Who / what | x | Line | Note |
   |---|---|---|---|
   | Tree | 273 | the wall | between the ficus (to 227) and the logo; 86 wide, 157 tall |
   | FILES cabinet | 540 | the wall | locked piece, stays |
   | Sofía | 383 | mid 458 | right of the tree |
   | Pam | 488 | mid 458 | 105 right of Sofía; throws from here |
   | Don | 592 | front 500 | in front, left of Pam's desk; at frame 0 in his doorway (905, 404) |
   | Robot, scan | 664 | mid 458 | beside Don |
   | Robot, tree | 184 | mid 458 | left of the tree: bars it (P2) |
   | Robot, Sofía | 299 | 440 | upstage on Sofía's left, faces 85 apart: bars her baubles (P3) |
   | Robot, end | 364 | mid 458 | beside the barred tree (P5); the women have gone to Don |

   Setups (x2.5 unless named): S1 Don's door; S2 the wide (x1.5); S3 Sofía + Pam; S4 Pam + Don ("Nice balls.");
   S5 Don + robot (scan); S6a robot + tree (P2); S6b robot + Sofía (P3); S7 Pam + Don (the throw, P4); S8 robot +
   barred tree (P5). The spacing leaves about 1 px of slack (see `happy-compliance-set-audit-v1.md`).
6. Set sheet `hc_set_sheet_v1.png`: the clean room, the zones with one job each, the camera setups (×1.5, ×2.5,
   ×3.5 only), and two real 9:16 frames on the set.

**Checks:** locked Blueprint stills rebuild byte for byte with the switch off; `set_gate` on the two frames; every
sign whole or out in each setup; `canon_sync` after the canon piece is merged and pulled.

**Out:** prop sheets, the plan, the set sheet; canon PR `xmas-room`.

**Stop 2:** the sheets, one at a time if he prefers. His word on each prop sheet lets that prop into a shot; his
word on the set sheet unlocks stage 3.

**If it fails:** a locked piece is never moved to make room; the mark moves, and the plan is redrawn first.

### Stage 3. The cast in the room

**Entry:** stop 2.

**Do**
1. Line-up `hc_lineup_v1.png`: Sofía, Pam, Don, the robot on their marks at the sizes of D6, heights from
   `characters/uptimez-team-lineup.png`, costumes from the xmas sheets at full size.
2. `src/hc_canon.py`: one way in for hands (`canon_enforce.setup(edition="2026-12-13")`), the `mf_canon` /
   `tg_canon` pattern; Pam through the fixed canon rig (arms drawn once).
3. Hand-jobs table `happy-compliance-hand-jobs-v1.md`: every hand in every shot, its row from the canon page.
   Known jobs to name:

   | Beat | Who | Job |
   |---|---|---|
   | Shaving | Don | the razor: a held thin object (row to be named from the page) |
   | Robe snatched shut (D3 A) | Don | `fist` on the lapels |
   | Two baubles at the hip | Sofía | a round object in each hand: palm-side hold |
   | Thumb up at "Violation resolved." | Don | `thumb`, thumb up |
   | Handoff | Sofía → Pam | taking and letting go: reach open, the bauble inside the hand before it moves |
   | Mask up, then dropped | Pam | held flat card |
   | The throw | Pam | wind-up and release, the hand in frame |
   | Slapping bars on | Robot | the robot's own two hands (rest, gripper); no human finger |
   | At rest | all | `quiet` |

   A job with no row is not drawn: three silhouettes and two cold viewers first, then his pick (canon rule 0.2).
4. Arm rules on in every build (FOLD, ELBOW, STRAIGHT); exceptions only by name, per drawing.

**Checks:** canon self-tests; the hand sheet at 100 % and 270 px; the harness.

**Stop 3:** the line-up and the hand-jobs table. His word unlocks stage 4.

### Stage 4. The 0:01 joke

**Entry:** stop 3.

**Do:** D3 A (picked 14 Dec) as stills, three frames, (before, the action, after), in the room, under the app
overlay. For each: the action named in one sentence with no word read and no sound needed, and the frame number
where it lands (by frame 30).

**Checks:** two cold viewers, shown the three frames only, say what happened. An option they cannot tell back is
shown to him as failed.

**Stop 4:** the stills with the viewers' words. If they cannot tell A back after two tries, B and C are drawn and shown. That pick fixes frame 0, and with D5 the last shot.

### Stage 5. Shot list and board

**Entry:** stop 4.

**Do**
1. `src/hc_scenes.py`: the one source for the shot list, the board and later the film.
2. Shot list `happy-compliance-shot-list-v1.md`, one row per shot: time, zone, setup, size, who is in frame,
   the action, the reaction, eyelines, the line and its place from `docs/rules-bubbles.md` (`side`, `reframe`,
   `overhead`, `above`, `card`), the hands' rows, which fault of section 2 it closes.
3. Framing rules applied to every row:
   - three sizes only; no more than one size change per two seconds;
   - a spoken line has its own shot with wall for its box; two-shots carry reactions without text;
   - faces and declared story props above y 720 and out of x > 470, y 380–860, measured where the rig drew them;
   - a sign whole or out, at both ends of a move;
   - nobody in front of a face; the robot reaches from the tree side (F5);
   - cause and effect in one frame (the throw and the hit, D4);
   - the same cast on both sides of a cut; an entrance caught mid-step;
   - an action under half a second gets a pause before and time after.
4. Bubbles: `speech.series_look()` and `speech.draw`; the robot's shout as the canon's yellow shout row if that
   row exists on the canon page by then, otherwise the robot's normal look. Line 9 is spoken by Sofía on screen.
5. The board `hc_board_v1.png`: every shot as a still at 540×960, plus the same board under the app mock.
6. The loop on the board: the last frame beside frame 0, and one line saying what moved on in the story.

**Checks (each planted first):** `speech_gate` on every bubble frame; `set_gate`; dead zones on faces and props;
sign check; canon hand checks with the log reset per frame; the arm rules. Then two cold viewers on the whole
board, mute, with the loop question: at least 4 of 5 beats each.

**Out:** the scene file, the shot list, the board, the cold test page `happy-compliance-cold-test-v1.md`.

**Stop 5:** the board with the checklist and the viewers' words. His word unlocks stage 6.

**If it fails:** shared misreads are fixed first (essence before polish). Budget: three boards. A shot misread
after three fixes is cut and its thread carried elsewhere.

### Stage 6. Motion strips

**Entry:** stop 5. A board does not approve motion.

**Do:** 10 fps PNG strips of the four bars that carry the film: the 0:01 joke; the censoring of the tree and of
Sofía's baubles; throw, hit, fall; the last second into frame 0. Walks use the canon legs rows (`front`, `side`),
at the film's own rate, the stance foot at 0 px of slide.

**Checks:** the strip looked at frame by frame; two cold viewers on the 0:01 strip and the throw strip.

**Stop 6:** the strips. His word unlocks the first render.

### Stage 7. Rough cut 540 with sound

**Entry:** stop 6 (this is the word to render).

**Do**
1. Render 540×960, 30 fps, acting on the film's drawing rate, lip sync on all ten lines (`docs/rules-lipsync.md`).
2. Sound `src/sound_hc_v12.py`: the ten takes, dry; effects only on things seen; the bed carried through the tail
   into frame 0 (F4). Music: v11's sleigh-bell bed unless he asks for another.
3. Side-by-side regression sheet v11 | v12 for the beats that stayed.

**Checks, on every frame they apply to:** `tools/motion_gate.py` (mouths, holds, silence, a `--voice` box per
line); `tools/loop_gate.py` (all six, L5 included; `--validate`); `speech_gate`; continuity between neighbouring
frames with every spike a declared cut or impact; frame count after muxing; loudness −14 to −16 LUFS, true peak
≤ −1 dBTP; the harness. Then the cold mute test on the film (two fresh viewers, 4 of 5 beats).

**Out:** `uptimez_xmas_anim_v12.mp4` (540), `happy-compliance-gates-v12.md` with each gate's result and a frame.

**Stop 7:** the rough cut. He listens to the speech himself. Notes come back as a triage table (OK / partial /
fail / disagree, with frames), then one fix round. Budget: three rough cuts.

### Stage 8. Master, cover, docs, merge

**Entry:** his word that the rough cut is the film.

**Do**
1. 1080×1920 master; scaled down and compared with the 540 frame by frame; a rebuild from a clean checkout.
2. Cover through `/cover`: three variants, the OK/FAIL audit against `docs/rules-covers.md` (one emotion, one
   conflict, one main object, few words, no cut sign, no empty band); he picks.
3. Docs: `happy-compliance-film-v12.md` (the film as built, shot by shot), `build.sh xmas12`, the README section,
   `INDEX.md`, the lessons learned into `docs/lessons.md`.
4. 1080 renders stay out of git (`.gitignore`); the 540 and the cover are committed.

**Stop 8:** the master and the cover. "tinka" → commit and push the branch. "suliek" → merge. Whether v12
replaces v11 as the release is his to say.

## 6. Files

| New (v12) | Does |
|---|---|
| `src/hc_scenes.py` | the one source: shot list, board, film |
| `src/hc_room.py` | the Blueprint room through a 9:16 view, episode 6 state, the Christmas switch on |
| `src/hc_canon.py` | hands and rigs through the canon, edition `2026-12-13` |
| `src/hc_props.py` | the prop sheets' drawings (from `xmas_set`, not edited there) |
| `src/hc_regress.py` | the harness |
| `src/sound_hc_v12.py` | the mix |
| `happy-compliance/happy-compliance-*.md` | this plan, lessons, hand jobs, shot list, cold tests, gates, film as built |
| canon `src/bp_set.py` (branch `xmas-room`) | the `XMAS` switch, off by default |

## 7. Protect list and series check (stage 1)

Written at stage 1 (14 Dec, after "proceed" on stop 0) and not changed after without Tomas's word. Every cut, trim or
review note from here on is checked against these five. A change that removes one is refused or replaced by a version
that keeps it (G6).

| # | Protected | Why it carries the film | Shot it lives in (stage 5) |
|---|---|---|---|
| P1 | **Don, mid-shave in an open robe, looks at Sofía's two red baubles: "Nice balls. I've got two for you."** | The offence the whole film answers. His face and her two baubles read in one frame. | his single, ×2.5 |
| P2 | **The robot scans Don, clears him (✓), and censors the tree instead.** | The episode's line in STORYLINE (6): "Governance censors the tree, not the boss." The scan must be seen to pass him. | robot + Don two-shot, then the tree |
| P3 | **Sofía's own two baubles get barred while she holds them.** | The robot's procedure reaches the victim: the escalation, and her anger, in her own hands. | Sofía + tree, robot by arm only |
| P4 | **"Get him." → "Human in the loop.": Pam drops her cardboard mask down over her eyes (it goes on) and throws.** | The humans do what the robot won't. Pam's costume pays off (a concept decision of 12 Nov). | handoff two-shot, then the throw two-shot |
| P5 | **The censored tree and the smug Santa robot: "Happy compliance!"** | The title line and the iconic image; the cover is built from it. | the last shot, above y 720 |

Kept with the protect list, not up for trims: the ten lines word for word; the "Eww." pair; Don's thumbs-up at
"Violation resolved." (his relief is the turn into P4).

### G0, the series check (against `STORYLINE.md` v3.5)

| Rule | Happy Compliance v12 | State |
|---|---|---|
| Two wants collide | Don wants to be the party's big man (flirts as the boss). Sofía wants him answered without having to do it herself. The robot wants the rule satisfied by procedure. | pass |
| One comic mechanism | Governance hits the wrong target: it protects the company from a tree and from the victim's baubles, never from the boss. | pass |
| One iconic image | The fully censored tree with the smug Santa robot (P5). | pass |
| Status moves in every scene | Don up (the boss in a robe) → the robot above him (scan) → Don up again (cleared, thumb up) → Sofía and Pam take it into their own hands → Don on the floor → the robot on top ("Happy compliance!"). | pass on paper; proved on the board (stage 5) |
| The robot is technically true | It detects "inappropriate balls" and censors balls; every bar is literally correct. | pass |
| Works on mute; silent signatures | Don snatches his robe shut at 0:01 (his vest-straightening, in a robe); Sofía checks who noticed (before "Get him."); Pam starts fixing (the mask, the throw); the robot stamps a bar on everything (its report). | pass on paper; cold mute test at stages 4–7 |
| The first joke is physical by 0:01 | D3 A: the bar flies at his open robe, he snatches it shut, the bar slaps the door bauble. Frame named at stage 4. | open until stage 4 |
| The image loops, the story advances | D5 A: the last shot is the robot and the censored tree with Don gone from it; the bar peels off and flies to the door, and frame 0 is that bar arriving at Don. What has moved on: the women answered him and the robot is still censoring the wrong thing. To prove on the board: the join reads as the next bar, not a rewind (L:819, RL:38). | open until stage 5 |
| Length 40–90 s | About 33 s, under the series' 40 s floor. Kept: it was approved at this length, and the beats are not padded to reach 40. Flagged here so the floor is not silently broken. | flagged |
| Canon locks | Nothing touches Find, the throne, Father or the Client. Pam's love for Don shows only in the hesitation before the throw (unchanged from v11). | pass |

## 8. Version ledger

One row per build shown to Tomas. A stage over its budget is blocked until a row says why.

| Date | Stage | Version | What changed | Result |
|---|---|---|---|---|
| 14 Dec | D | — | decisions D1–D8 | all A (D3: only A to stills) |
| 14 Dec | 0 | harness v1 | `hc_regress.py`, baseline 45 frames of 5 films (commit 59bb053) | check green; plants FRAMES, FILES, CANON all caught |
| 14 Dec | 0 | harness v1b | first baseline was drawn without the repo fonts; fonts installed, baseline rebuilt | rebuilt v11 frames = shipped file to compression (1.9–3.0/255) |
| 14 Dec | 0 | subagent: lessons collector | shown lessons.md and five rules pages | `happy-compliance-lessons-v1.md`; 6 lines spot-checked |
| 14 Dec | 0 | voices | Kokoro installed, `sound_xmas.py mix` → `sound_xmas8` → `sound_xmas10` | mix rebuilt, 32.9 s, envelope correlation 0.975 with v11 |
| 14 Dec | 2 | sheets v1 | room `hc_room.py`, `hc_stage2.py`: plan, set sheet (8 setups), props | own check: Pam/Sofía overlap |
| 14 Dec | 2 | subagent: set auditor | shown sheets v1, set-16x9, CANON, line-up, code, plan | 25 points, 6 FAIL (cabinet removed, bunting, overlap, S6 tree, S7 rail, bunting at 270) |
| 14 Dec | 2 | sheets v1b | cabinet back, tree to 273 (smaller), marks solved, S6 split, bunting two words, robot at v11's size | `hc_layout_check.py` clear, plant caught; 4 decisions for Tomas |
| 14 Dec | 2 | sheets v1c | Tomas: layout A, bunting A (MERRY XMAS), blind A, tree A | bunting redrawn; layout check clear |
| 14 Dec | 2 | outside review 2 | 7/10, polish; triage: three causes | Tomas "proceed" |
| 14 Dec | 2 | sheets v2 | dressing at room scale, one bar in two sizes, S2/S4/S7 re-solved, 270 sheet, S6b options | layout check clear; regress green; S6b A/B for Tomas |
| 14 Dec | 2 | S6b = B | x3.5 on Sofía, robot out of frame at its tree mark, its arm in | Tomas "B"; outside review 3: robot hand options (palm, finger) not used: the canon robot has rest and gripper only |
| 14 Dec | 2 | canon switch | DITreneris/uptimez branch `xmas-room` (local, not committed): `src/bp_xmas.py` + `bp_set.XMAS` (off by default) | locked stills with it off byte-identical to this machine's own baseline; canon module draws the same pixels as `hc_room` (tree, wall, door) |
| 14 Dec | 3 | hand jobs v1, arm A/B/C | `happy-compliance-hand-jobs-v1.md`; `hc_robot_arm_silhouettes_v1.png` | for Tomas: arm A/B/C; bauble hold check (grab / wrap_palm) at the line-up |
| 14 Dec | 3 | arm v2 (C2, T) | repo search: Secret Santa v6 stamp arm, Office Noir 2 telescope; A/B/C dropped | for Tomas: C2 or T |
| 14 Dec | 3 | arm = T | Tomas "T": Office Noir 2 telescope + canon gripper | recorded |
| 14 Dec | 3 | edition check | animator pins the canon at d11ab8d: edition 2026-12-13 is not there; `canon_sync --pull` from uptimez main fails (the tool does not copy hands_v13_handle.py, hands_v14_sheet.py); pull reverted | decision for Tomas |
| 14 Dec | 3 | import fix | hc_stage2 imported day1_bp_room, which sets the canon up as edition 2026-12-10 at import: its depth scale now copied by value | layout check clear |
| 14 Dec | 3 | line-up try (2026-12-11b) | the four rigs under canon_hands.people() | Sofía 0 canon hands (her own _arm); robot got human hands (must be rest/gripper); eye lines: Pam ~6 % above Sofía |
| 14 Dec | 3 | canon pull (A) | Tomas "darom": canon_sync FILES + hands_v13_handle.py, hands_v14_sheet.py; `--pull` uptimez main 09218a9 (15 files), plant caught; edition 2026-12-13 now here | hc_regress all green (pull files listed as allowed edits) |
| 14 Dec | 3 | hc_canon.py | runtime wrappers, edition 2026-12-13 by name via canon_enforce: Sofía's arm through kit.arm + canon hand, nurse sleeve as a costume layer, no nail; her rig's own bauble balls skipped; Don/Pam under people(), own balls skipped, razor hand redrawn over the handle; robot rest / gripper | canon hands: Sofía 2, Pam 2, Don 3 (razor redraw); hc_regress LEAK green |
| 14 Dec | 3 | eye line | heads measured from the rigs on line 458: Pam's head 150.4, Sofía's 139.4 (+7.9 %: her nurse cap made her top tall, so she was scaled small). A Sofía up: layout fails S3 EDGE, S6a IN (two nudges tried, then stopped); B Pam down: layout clear. `hc_stage2.EYE_LEVEL` switch, None = stage 2 | for Tomas: A or B |
| 14 Dec | 3 | bauble hold | hc_bauble_hold_v1.png: A grab (the bauble covers the hand: fails), B wrap_palm (reads), C pinch on the loop (v11's hang; reads best at film size) | for Tomas: B or C |
| 14 Dec | 3 | bauble = pinch | Tomas "C pinch" + fix the wrist, check left/right; Sofía's rig with JOBS pinch, the bauble's loop at the contact (hands_v9_pinch.RIM_X), the hand drawn again over it | hands_lr: thumbs toward the body, mirrored; faults [] (2 hands) |
| 14 Dec | 3 | pinch wrist | pinch v9.1 (1 Dec) keeps its own round wrist stub (0.60 w), older than the taper (11 Dec): a knob on the taper's wrist. hc_canon.PINCH_WRIST: the stub cut at the palm's back (as wide as the taper's wrist), skin over the seam (quiet v8's joint). Try 1 (hands_v6.wrist piece) left open line ends: dropped | hc_pinch_wrist_v1.png; a canon fix (pinch on the taper) is Tomas's call, in uptimez |
| 14 Dec | 3 | Pam's hands | Tomas "pam rankų nematau": pam_xmas clips kit.person at the cardigan hem, which cut her hands off (v11 too). hc_canon records her arms inside the clip and draws them after it, canon hands, pam_mf's one-wrist sleeve | Pam 2 canon hands, faults []; hc_regress all green |
| 14 Dec | 3 | wrist joint (canon, A) | Tomas: both wrists stuck on, "tvarkom A". uptimez branch canon-wrist-joint (local, from main 09218a9): hands_v15_wrist.py (quiet v8j, pinch v9.2: one silhouette from the taper into the hand, tangent to the palm, a cuff line where a sleeve ends), arm_taper.LAST (no drawing change), edition 2026-12-14 (CURRENT stays 2026-12-13). Film patch PINCH_WRIST superseded | canon self-tests pass; cold viewers round 1: Pam 2/2, Sofía 1/2 (a ledge: the pinch outline sat 1 unit out) → flush fix; round 2: 4/4 for the new joint. Notes: Pam's quiet hand reads as a mitten (v8's design); one viewer reads the cuff line as a cut. hc_wrist_joint_v1.png → Tomas |
| 14 Dec | 3 | Pam: quiet v8j dropped | Tomas: the new quiet joint was a regression of an approved hand. Removed from the uptimez branch: edition 2026-12-14 = pinch v9.2 only, quiet stays v8. Pam is approved as she is (as Raises v5); not touched again | Pam closed |
| 14 Dec | 3 | Sofía pinch, thumb out | Tomas "B": on her hanging arms the thumb on the outside, low (the hooked index outside read as a thumb: swapped hands). hc_canon.THUMB_OUT, this job and this film only; the hands_lr log records its own pick (toward the body), so its check does not see the flip: an exception, written here | Tomas "tvirtinu" (hc_pinch_thumb_out_v1.png) |
| 14 Dec | 3 | eye line = A | Tomas "A": Sofía up to Pam's head (hc_stage2.EYE_LEVEL "SOFIA_UP", x1.079). Solver (hc_layout_solve.py TREE SK) gives slack -0.9 for the stage-2 layout; instead two moves, checked: SOFIA mark 383.1 → 387.0, S6b cx 362.1 → 367.5 (S3, S6a, S6b were the fails); BAUBLES (bar) → (387.0, 391.4) | layout check all clear, plant caught; hc_regress all green; setups 270 and line-up rebuilt |
| 14 Dec | 4 | 0:01 stills, D3 A | hc_stage4.py: S1 x2.5, frames 12 / 20 / 27; razor handle_grip (v6 at film size), robe edge clutch, the shut robe new drawing (opt-in ROBE_SHUT). Try 1: bar at the chest; try 2: bar at the boxers, bauble's top left showing | cold viewers 4 (2 per try): all 4 tell back "bar comes to censor, he snatches the robe shut, the bar loses its job"; 0/4 read the bar on the door bauble ("knocked the bauble off" 2, "on the door / his head" 2). Two tries: stop 4 → Tomas |
| 14 Dec | 4 | A1 locked (Tomas 6.5/10) | A2, B, C not drawn. hc_stage4.py → hc_joke_a1_v1.png: F08-12 the bar in from the top right above his head, nose-down along his right side (0 dark px in the rail, measured), flat onto the boxers; F16 eyes down + small gasp; F20 robe snatched (clutch below the badge, pull folds), mouth 25-40 % smaller (kit.MOUTH 0.45-0.6 for the shock O); F24 the bar tips and drops (above y 720; leaves out the bottom); F33 deadpan. No bauble contact; bauble unchanged | cold viewers 2/2 tell back "bar covers his crotch, he shuts the robe, the bar falls off its job"; reaction "natural-deadpan" 1, "too flat" 1; both: F12/F16 looked the same (→ F16 now eyes down + gasp); the grey half-disc at his right hip is the CEO door's handle (set), not the bar |
| 14 Dec | 4 | A1 motion, 540 | Tomas "darom": hc_stage4.py motion, F00-39 at 30 fps, no sound (hc_joke_a1_motion_540.mp4, x3; _slow at 8 fps; strip). Neighbour change spikes: F08-11 (the bar in), F19 (the robe shut in one frame: the snatch, declared), F24-26 (the drop) | seen on the strip: F00-07 hold still (no breath, no razor stroke); the drop leaves through the bottom right (F26 below y 720 in transit only); not yet shown to viewers |
| 14 Dec | 4 | A1 motion v2 (review P1-P5 + razor stroke) | Tomas "taip" after the triage (the review's "phone" is the razor). hc_stage4.py motion: razor stroke F00-07; bar in fast, 7 deg overshoot F12-14; eyes F13, head dips (chin) F14, small gasp F15; reach F15-16 (palm, grab), the flap turns about the neck with the fist F17-21 (robe_edge, ease-out), fist below the badge; bar tips about its left end F20-23, falls straight down accelerating F24-28; eyes front F28-31, one blink F33-34. Largest neighbour change 2.5 (F09, the bar in); the robe no longer switches in one frame | cold viewers 2/2 (14 frames, 270 px): robe pulled by his hand (1: "could read as swinging shut"); bar tips and falls out the bottom; end calm/blank (1: "too flat, no payoff"). Both: the razor in the foam reads as a phone / a white lump (2/2): not fixed, the costume's look |
| 14 Dec | 4+ | razor v2 | Tomas "taip": hc_stage4.RAZOR_V2 (opt-in): 1.25x, dark handle, silver head with its blade edge, held head up toward the ear; v11's thin pink track foamed over (it read as the "stick": the old "phone/toothbrush"). Try 1 (1.6x, ang 1.1): the head over his mouth; try 2: the head at the foam's top edge, so the new shaved track falls outside the foam | cold viewers 2 (3 frames, 270 px): "best guess a razor, shaving" 1; "a foam can or a phone" 1. Two tries: options to Tomas (hc_razor_v2_cmp.png) |
| 14 Dec | 4+ | razor B: the stroke | Tomas "B": F00-07 the razor hand eased down the cheek (ik, bt+19 → bt+43), the head from the foam's top to its middle, the shaved track (head-wide, inside the foam) growing behind it (TRAIL). Motion v3 (hc_joke_a1_motion_540_v3.mp4, _slow) | cold viewers 2 (F00-07 at 270 px): "most likely a razor, shaving" 1, "probably shaving; could be a can or a phone" 1; both: the stroke is too small to see. Before: 0/6 → v2 1/2 → B 2/2 "probably shaving". Loop join: the track is gone again at frame 0 (stage 5) |
| 14 Dec | 4+ | razor: longer stroke | Tomas "daryk ilgesni": hand bt+7 → bt+44 (1.5x), from above the foam; a low-elbow ik was tried (the forearm crossed his chest over the badge: dropped), pam_mf.ik's outward elbow kept. Motion v4 (hc_joke_a1_motion_540_v4.mp4, _slow) | cold viewers 2 (F00-07, 270 px): "a razor... shaving his face, moving the razor through the foam" 1; "most likely a razor, could be a small spray can; moves it across the foam: shaving" 1. Both read shaving and see the stroke; nobody says phone |
| 14 Dec | 5 | board v1 | Tomas "tinka" (the five choices). src/hc_scenes.py (22 shots, 34.0 s), hc_board_v1.png + _app. Bubbles: the series look; the two-shots use the `above` place (TOP_FIRST, a point in the wall over the speaker), shot 2 `side`. Gates run: speech_gate on all 10 bubbles (first run 9 fails: over a face, robot tails unchecked → above + the robot tint: 10/10 OK); faces dead zones (planted face in the rail caught): 0 faults. NOT yet run: set_gate, sign check, canon hand log per frame, arm rules | cold viewers 2/2 at 5/5 beats; loop partly; shared misreads: handover (17), the throw not shown (20), the bar in 22, the tick in 11 (happy-compliance-cold-test-v1.md) |
| 14 Dec | 5 | board v2 + dynamics | Tomas "tvarkom ir planuojam dinamika": board v2 (23 shots, 20 split in 20/20b), hc_board_v2.png + _app; happy-compliance-dynamics-v1.md (every shot's motion, frames, easing, holds; the loop; the four strips for stage 6). Gates: speech_gate 10/10; faces dead zones 0; canon hands 0 (log reset per cut); arm rules: FOLD on Don's razor arm (POSE_JAW, 22 deg, v11's approved jaw pose) and the robot's straight arms (150-180, a robot) and two straight reaches (152-165); set_gate not run (this room has no PROPS table); signs: the FILES cabinet's labels cut at the S3/S4/S7 edge | cold viewers 2/2: 5/5 beats, loop mostly yes; 11, 17, 23 now read; the throw reads as "placed on his head" (needs motion), the wind-up's bauble hidden by its bar |
| 14 Dec | 5 | review triage + fixes | Tomas: "jei nesutinki, tai nedarom" (no nose, no edit-cut loop, shot 3 stays 2.0 s); "taip" to fixes 1-6: wind-up bauble visible (its bar small, off-centre), the hit's flight arc, the loop bar exits where/as it enters at F08 (S8 (446.3, 228), rot -1.15), dynamics plan (13: in, place, let go, out, react; 20b: arc, hit, 0.6 s hold), S3's cabinet labels blank (cut by the edge), arm exceptions written in the shot list | cold viewers 2 (the ending A-F): the throw "throwing or flicking" 1, "ambiguous thrown/placed" 1 (stills); the loop bar seen again in F 1/2 |
| 14 Dec | 6 | strip: the throw and the hit | hc_scenes.throw_motion: 48 frames, wind-up 0-8 (out to the side, up), held 9-10, the whip over the top 11-14, release 14, the arc 14-17 with a trail, hit 17 (impact lines to 20), hold to 38, the topple starts 38-47 and the cut comes before he leaves the frame (a fall to the floor = face under y 720, v11's F2; the thud on the next shot). hc_s6_throw_540.mp4, _slow, hc_s6_throw_strip_10fps.png. Zones: 0 faults (the head measured inside the lean) | cold viewers 2/2: "reads clearly as thrown: wind-up, overhead swing, an arc with a trail, the impact"; shared: the ball on his head looked like a different object (an apple, no bar) → the same barred bauble, the same size, after the hit; one: in flight only ~1 frame at 10 fps |
| 14 Dec | 6 | throw try 2 (near arm) | Tomas: try 1 FAIL (the far arm crossed the body and ended under the other arm's armpit; drawn under it by the replay order); "daryk" with the near arm. hc_scenes.throw_motion v2: the near (screen-right) arm steered by its hand through pam_mf.ik, release on 12, 5 frames in the air; arm rule run on every frame | FAIL by the gate: ELBOW (chicken wing) frames 3-4, 11-15; FOLD 22-58 deg in the wind-up (6-10); Pam and Don stand ~100 units apart in S7, so an overhand throw at arm's length reaches into Don (reads as shoving it into his face). Don's own 22/65 deg are the written exceptions. Two tries: stop, options to Tomas (hc_s6_throw_try2_strip.png) |
| 14 Dec | 6 | throw try 3 (her RIGHT hand, overhand) | Tomas: "piktas metimas dešine ranka", "DARYK". Right arm (screen-left) via pam_mf.ik, drawn over the other arm (hc_canon.PAM_TOP); starts wound up = shot 20's pose (WINDUP_HAND, shot 20 changed to match); release beside the head on 12, follow-through out at her side (13) then across the belly | Arm gate 0 faults (Don's 22/65 are the written exceptions); zones 0. Cold viewers 2/2: a throw, right arm, no armpit, nothing over the face; BUT 2/2 read it casual/deadpan, not angry (12 still frames, flat face), and frame 13 (arm out sideways, away from Don) reads wrong, 13->14 pops. Options to Tomas |
| 14 Dec | 6 | throw A (Tomas: "A") | Pam face "fury" (pam_xmas3: V brows, clenched teeth; shot 20 too), body lean back/forward about her feet, a rage tremble in the hold, release above her head on 12, in-betweens 13 (her side, by the cheek) and 14 (across the chest), the far hip 17; the flight starts from the hand's device point | Arm gate 0 faults, zones 0, bauble in frame on every frame. Cold viewers 2/2: a throw, right arm, angry face, no armpit, nothing over the face. 2/2 still: frame 13 swings AWAY from Don (reads as a backswing after the release), 13->14 pops; the hold 0-11 reads static. Cause: Pam is drawn front-on, so a follow-through toward Don has to cross her face. Options to Tomas |
| 14 Dec | 6 | throw A1 (Tomas: "A1") | hold 0-3 (shaking), cock-back by the ear with a small lean back 4-8, whip up with a lean forward 9-11, release above her head 12; on 13 the arm is already across her belly, speed lines from her shoulder (left of the face) down to the hand, 13 strong, 14 faint | Arm gate 0 faults, zones 0, bauble in frame on every frame. Cold viewers 2/2: an angry overhand throw with her right arm, the arm goes down and across toward Don (the direction now reads right), nothing over the face, no armpit. Still noted 2/2: 12->13 reads as a jump even with the lines; the forearm across the belly looks short (upper arm hidden); the hold/cock-back reads nearly still at thumbnail size. Sent to Tomas |
| 14 Dec | 6 | throw closed | Tomas: "tinka" on throw A1 (hc_s6_throw_540.mp4). Locked: right arm overhand, fury face (shot 20 too), WINDUP_HAND, release on 12, speed lines 13-14, flight 12-16, hit 17. Exceptions written: none new (the gate passes). Not committed | next: the censoring strip (12-13) |
| 14 Dec | 6 | censoring strip, shot 13 (Tomas: "taip") | hc_robot_arm.arm_T (arm2's T telescope, the gripper's prongs opening) + hc_scenes.censor_motion, 60 frames: in 0-7 (ease-out), held over her baubles 8-13, one press down 13-18 (slap 18, a soft settle), the gripper opens 20-23, out 23-38 (ease-in), the bar stays; Sofía smile 0-4, surprised looking down 5-19, horrified 20-37, horrified at the empty edge 38-41, furious 42+ | Arm/hand gates 0, zones 0. Cold round 1 (2 viewers): the bar flew in alone 2-6, the placing went up and down, the unimpressed face read sultry -> fixed. Round 2: the four steps read 2/2; noted the hover above the baubles, the 18->20 jump, a stalled hold 20-28 and a rushed exit -> fixed in v3 (not cold-tested again). 2/2 read the bar at her lap as a cheeky double meaning. Sent to Tomas |
| 14 Dec | 6 | censoring closed | Tomas: "paliekam": the bar at her lap stays (the double meaning is wanted), hold2 unchanged; censor_motion v3 locked. Not committed | next: the ending and the seam (21-22 -> frame 0-12) |
| 14 Dec | 6 | ending + seam strip (Tomas: "einam") | hc_scenes.bar_out_motion (shot 22, 39 frames, as the dynamics row): the tree's bar 0 lifts about its left end 0-6, grows to the hero size and flies over the robot's hat 6-20 (ease-in, a trail), on 20 at S1-F08's screen place/size/angle (measured: hc_s6_seam_match.png), on 21 at F07's, gone 22; robot eyes follow; hold 22-38; then joke_motion F00-12 | Zones 0. Cold viewers 2/2: the bar leaves over the hat and lands on Don's boxers, read as a callback, not one flight (1 'partly the same bar', 1 'probably the same bar'). Causes 2/2: ~25 frames with no bar across the cut (hold 22-38 + F00-07), nobody launches it (the robot's arms stay still, its eyes don't visibly follow). Options to Tomas |
| 14 Dec | 6 | seam v2, screen direction (Tomas: v1 flew out left-to-right and came in at Don right-to-left; "A") | bar_out_motion: off the tree up the tree's left side, out at the top LEFT on 18-20 at F07's angle (-1.0) and the hero size; S1 brings it in at the right moving left = one direction across the cut. Rule from now on: every cut with a moving thing is checked for exit edge -> entry edge | Zones 0. Cold viewers: 1 'mostly one flight: leaves left, comes in right, still moving left'; 1 expected the same side (a second bar). 2/2: the gap without the bar (hold 22-38 + F00-07, ~25 frames) is the biggest risk. Sent; the trim asked |
| 14 Dec | 6 | seam: the end cut (Tomas: "taip tvarkom") | shot 22 ends on 21 (22 frames, 32.70-33.43), the hold 22-38 gone; film ~33.4 s; shot list, dynamics and SHOTS updated | the gap without the bar is now F00-07 only (8 frames). Not committed |
| 14 Dec | 7 | rough cut 1 (Tomas: "proceed") | src/hc_film.py (picture: the approved strips as they are + every other shot per its dynamics row, breathing, blinks, lip sync on the ten lines with a talking bob), src/sound_hc_v12.py (ten dry takes, effects on things seen, the bed on a ring through the seam). uptimez_xmas_anim_v12.mp4 (540) | gates: happy-compliance-gates-v12.md (all pass but L1 seam = a declared cut, shot 9 entrance in the rail, loop_gate --validate gap on L5). F4 closed (L5 pass). Cold 2/2 5/5 beats, loop no; shared misreads: the bauble on Don's head read as a hat, the foam as a sack. hc_regression_v11_v12.png. Not committed |
| 14 Dec | 7 | shot 3 push-in (Tomas: "Gal greičiau parodome eglutę ir zoom prie merginų", "Darom", strip hc_s7_push_in_strip.png, "Proceed") | shot 3: 22 frames, wide 0-8, push-in S2->S3 8-20 (the film's first camera move), heads turn on 15, no cut into 4 (21->22 identical); every later shot 1.27 s earlier; film 965 frames, 32.17 s; shot list and dynamics updated | rough cut 2 below |
| 14 Dec | 7 | rough cut 2 fixes (Tomas: the bauble handed over without its bar, thrown with it; "robotas turi įvažiuoti greičiau, o HR raidės netelpa į lentelę, tvarkyti kanoniškai") | the handed bauble and the one in Pam's hand (18-19) carry the same bar as the throw (hc_scenes handover/mask); the robot's roll-in 6 frames (was 24); HR lettering: santa_robot's own HR_FIX (centred in the card, as storyboard v2 and Raises' robot_tg) switched on by hc_canon while the film draws, the shared module untouched | gates: motion PASS, loop PASS (all six), bubbles 0, the badge cut by the edge on entry frames 1-2 only, the robot's face in the rail 4 frames (entry). Not committed |
| 14 Dec | 8 | 1080 master (Tomas: "proceed") | hc_film.py master: the same drawing at 2x (cairo device scale, not an upscale), the 540 film's bubble boxes reused (hinted text at 1080 moved them: G5); uptimez_xmas_anim_v12_1080.mp4, 965 frames | loop_gate on the master: PASS (1080x1920, 30 fps, BT.709, -15.1 LUFS, TP -1.9). Scaled down against the 540 frame by frame: median 29-40 dB per shot; the dips (27-30 dB) are the line shots, the bubbles' text hinted differently at 2x (the boxes match). Rebuild from a clean checkout: needs a commit (not done). Cover and docs: next |
| 14 Dec | 8 | cover and release (Tomas: /cover; A picked by review; /grill-me: gold title, corner branches, nothing more; second review: "tvarkom tai su kuo sutinkam"; "give final 1080 commit and push") | cover_hc_v12.py: A, B, C, A2, A3; A3 the final cover (hc_cover_v12_A3.png, checks sheet). Final film: uptimez_xmas_anim_v12_1080.mp4 (965 frames, 32.17 s), rebuilt by hc_film.py master; the .mp4 is not committed (CLAUDE.md: renders stay out of git) | branch uptimez-happy-compliance-v12 pushed; merge on "suliek" |
| 14 Dec | 8 | merged (Tomas: "suliek") | main merged into the branch first (canon conflicts taken from main's newer pin ca166db, which contains 09218a9; canon_sync pass); the film re-rendered after the merge: 0 of 965 frames differ; PR #244 merged into main (6f68566) | done |

## 9. Seen on the way, not fixed here

Faults in other films or in the canon noticed during this work. Reported, left alone (rule 12).

| Date | Where | What |
|---|---|---|
| 14 Dec | DITreneris/uptimez, the locked Blueprint stills | Rebuilt on this cloud machine from main, the four locked stills and the ground plan differ from the committed files in 4-11 % of their pixels before any change (fonts or cairo version). The "rebuild byte for byte" rule only holds on the machine that made them. |

## 10. Subagents

Tomas, 14 Dec: "can we use subagents?" → "proceed". One agent draws the film (hands, sizes, set, bubbles, fixes);
subagents only read and check. None of them picks a variant or approves a still: findings come back to the main
agent, which brings them to Tomas.

| Stage | Subagent | Shown | Asked | Answer goes to |
|---|---|---|---|---|
| 0 | Lessons collector (background) | `docs/lessons.md`, `docs/rules-loops.md`, `rules-motion.md`, `rules-sound.md`, `rules-lipsync.md` | every rule that applies to this film, with file and line number | `happy-compliance-lessons-v1.md` (checked by the main agent before it is sent) |
| 2 | Set auditor | the set sheet, the prop sheets, `set-16x9.md`, `CANON.md`, the team line-up | anything invented, moved, cut or off-size against the canon | stop 2, as a table |
| 4 | Cold viewers ×2 | three frames per 0:01 option, nothing else | what happened, in one sentence | stop 4 |
| 5 | Cold viewers ×2 | the whole board, mute, in order | the beats told back; does the last frame lead into the first | `happy-compliance-cold-test-v1.md` |
| 5 | Frame auditor | every board frame at full size and 270 px | the work-order checklist per frame (head, two arms, two hands; nothing cut at the edge; nothing over a face; dead zones) | stop 5, as a table |
| 6 | Cold viewers ×2 | the 0:01 strip and the throw strip at 10 fps | what caused what | stop 6 |
| 7 | Cold viewers ×2 | the rough cut, mute | the beats told back, the loop | the cold-test page |
| 7 | QA auditor | the file and the gate list (G5, section 5 stage 7) | re-run the gates, open every flagged frame | `happy-compliance-gates-v12.md` |
| 8 | Cover reviewer | the three covers, `docs/rules-covers.md` | OK / FAIL per rule | stop 8 |

Rules for every subagent:
- A cold viewer is new each round. It never sees the script, the shot list, the plan or an earlier round.
- An auditor gets the rules pages and the frames, not the main agent's notes or reasoning.
- Renders and the harness run as background commands of the main agent, not as subagents (two CPU cores).
- Each subagent's run is one row in the ledger (section 8): what it was shown, what it said.

## 11. Open points

- D8 A: the Christmas switch is built here; Secret Santa v14 takes it with the tree off.
- Whether the ten voice takes rebuild here is answered at stage 0.
- The robot's yellow shout is a canon row only once it is on the canon page.
- The razor in the foam does not read (6 cold viewers and one review, 14 Dec: "a phone", "a toothbrush", "a white
  lump", "a Santa beard"). The costume's look (don_xmas), not the 0:01 motion: to be settled on its own.
- A1 drops the bar out of S1 at 0:01: where the bar comes from next round (v11 brought it back from the right to the
  door bauble) is a stage 5 question for the loop's join.
- Uptimez branch canon-wrist-joint (pinch v9.2, edition 2026-12-14): commit and PR on Tomas's word.
