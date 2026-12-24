# One Star v32: the move into the canon room, and the fixes (plan and process)

Tomas, 21 Dec 2026: "search one star video, ok/fail analysis, deep audit" → two outside audits brought for
comparison → "paliekam PAM rule, 1/5 before reveal, keep the plan" → "mums reikia migruoti į naują ofisą, pažiūrėk
mūsų canon, kaip tai padaryti" → "peržiūrėk chat, suplanuok detalų procesą .md".

This page is the process. Work moves down it one stage at a time; a stage starts only when the stage before it
has Tomas's word in the status table. If this page and a canon page disagree, the canon page wins
(`DITreneris/uptimez` `CANON.md`, `docs/rules-*.md`; animator `uptimez/CLAUDE.md`, `docs/lessons.md`).
The template is *Happy Compliance* v12 (`happy-compliance/happy-compliance-plan-v1.md`), which moved a finished
film into the same room; *Day One* v4 and E16 *Approved.* are the other two films already there.

- **Film:** UptimeZ episode 11, *One Star*. Folder `customer-success/`, files `cs_*` / `one_star_*` (working title).
- **Current version:** rough v31 (28 Nov, `src/cs_film_v31.py`), 67.25 s, 807 drawings, 1080×1920, −15.6 LUFS.
  Never released. Last committed video: `one_star_master_v13_540.mp4` (renders are not committed since 24 Nov).
- **Canon at the start:** uptimez main `b411555`; animator main `c737d33` (21 Dec). New drawing scripts call
  `import canon_enforce as ch; ch.setup()` (`CLAUDE.md` 4); the hands edition is written down by name at stage 0
  (`"2026-12-13"`, today's `CURRENT`) so a later edition never reaches v32 as a side effect (4a').
  `python3 ../tools/canon_sync.py --behind` must pass (`HANDS.md` step 0).
- **Branches:** animator `uptimez-one-star-v32`. Canon branch only if the room needs a new switch (the wall
  calendar, stage 2), named `one-star-room`.

## 0. Status

"Word" is Tomas's own word, quoted with the date. No word, no next stage.

| # | Stage | State | Tomas's word |
|---|---|---|---|
| D | Decisions (section 4) | D0–D4 picked; D5 dropped (F5 withdrawn) | "paliekam PAM rule, 1/5 before reveal", "keep the plan", 21 Dec 14:11; "kelsim visas likusias serijas, vardu zenkliukus nuimsim, … galim ir nerodyti, trumpinam, kur reikia", 21 Dec 14:18 |
| 0 | Branch, harness, v31 reference, lessons, voices | done (local commit a63c1d9, not pushed) | "proceed step by step", 21 Dec 14:39 |
| 1 | Protect list | done | "proceed", 21 Dec 14:41 |
| 2 | The room: props table, prop sheets, top-down plan, cameras | 2a done: 12 cameras (`os32_cams.py`, v3 with the canon's rest hands), act 3 in zone A; 2b done (v2 props, Tomas "proceed" 15:44) | "tvarkom", grill picks; "taip, taip" 21 Dec 15:14 |
| 3 | Cast in the room, hand-jobs table | line-up, badges off, table 7b v2; Gemini batch 1: OS-D4, OS-D6, OS-P2, OS-C3 cut; 3.5 → 3.5b throw v1 (7b v4); batch 2 + OS-P1 cut, the 7 piece, 4.3a from Gemini frames (7b v5); stop 3 board, Don's faces, the site plan prop, throw v2 (7b v6); **stop 3 passed** | "proceed" 21 Dec 15:44, 18:52, 20:37, 21:16; "tinka" 21:18 |
| 4 | The 0:01 joke and frame 0 in the room | DON from 0.0, frame 0 = 6.6a (seam 0 px), the gag 1.9 s (7b v7); **stop 4 passed** | "darom" 22 Dec 05:39, "daryk" 05:43, "tinka" 05:49 |
| 5 | Shot list and board (the audit fixes go in here) | not started | |
| 6 | Motion strips | not started | |
| 7 | Rough cut 540 with sound, cold viewers, the sound test with people | not started | |
| 8 | Master 1080, cover, docs, merge | not started | |

## 1. Why reopened: the open list

One list for every note from 21 Dec (Tomas's rule, 17 Dec: every agreed note is carried out or the version says
why not). Each row closes at the stage named, with a frame as proof. Times are v31's.

### 1a. From the audit of v31 (21 Dec, rendered from main)

| # | Fault | Where | Closed at |
|---|---|---|---|
| F1 | **v31 does not build on main.** Noir 2 v44 (8 Dec) added `LIMB44` to the shared `client_ob.client`; `cs_grips._round_shoulder_client` no longer finds its anchor line ("cannot find its shoulder"). A finished film changed by a later one. | build | 0 (reference), 3 (the new build) |
| F2 | **The speech gate fails:** 2.1, `BUBBLE outside the safe area (6, 382, 164, 504)` on "Let's fix this together." (it passed on 28 Nov). A failing gate is a stop. | 0:13 | 5 |
| F3 | **No cold viewers on the whole film since rough v5** (21 Nov). v14–v31 were checked shot by shot only. The sound test with people is still pending. | — | 7 |
| F4 | **Screens instead of action** (Tomas, 25 Nov: "the film lacks action"): **25.3 of 67.25 s (38 %) are inserts**, 12 of 35 shots (measured at stage 0, `regress32/v31_reference.json`): the post 1.2 (3.8 s), the reply 1.4b (2.2), dialing 2.1a (0.5), FRI 9:00 2.2 (2.3), the calendar 3.2a (0.8), the AI plan 3.4 (2.2), the taped plan 4.2 (2.7) and 4.3w (1.2), the pen 5.2 (2.5), the contact 5.3 (2.8), the update 6.2 (2.1) and 6.3b (2.3). Lesson 1: characters act, labels don't. | many | 5 (holds trimmed, a body reaction over each screen beat) |
| F5 | ~~0:22: the door and the paper roll with nobody in the shot.~~ **Withdrawn 21 Dec:** a 10 fps strip shows it is a gag, not an empty shot: the printout rolls across the floor from the robot and bumps into the front door (1.2 s), then the calendar tears THU 11 → FRI 12. It is redrawn in the room as it is. | 3.2 | — |
| F6 | **The crumpled printout reads as a blue gem** in his hand and on Don's head (0:30–0:32). Lesson 59: a prop reads at a glance. | 3.5, 3.5b | 2 (prop sheet), 5 |
| F7 | Composition: 0:01 wide (figures tiny in the bottom third, empty wall); 0:13 (Don squeezed left, 60 % empty); 0:23, 0:46, 0:47 (Sofía cut by the right edge, half her face at 0:47); 0:00–0:01 (Don's raised arm cut by the edge). Lesson 68; Tomas 17 Dec ("liliputų gaudynės", "1/4 perkrauta, 3/4 tuščia"). | 1.1, 1.4, 2.1, 3.3, 5.x | 2 (cameras), 5 |
| F8 | Bottom dead zone: the wide shots put bodies low (faces clear). | 1.4, 5.x | 5 |
| F9 | Loop: the last frame (wide room, FRI 12) cuts to frame 0 (medium, THU 11). Lesson 57: frame 0 is drawn by the same code as the last frame. The dates stay as Tomas picked (21 Nov). | seam | 4, 7 |
| F10 | Pam's hands: "Wait." at 0:34 reads curled, a claw, not the STOP palm Tomas picked (26 Nov); her hand on the phone at 1:00 is thin and does not read at 270 px. | 4.1, 6.3 | 3 |
| F11 | Name badges on everyone (DON, PAM, SOFÍA, VISITOR, HR) against the series rule of 17 Dec. **D2: off.** | all | 3 |
| F12 | Length: 67.25 s. The v13 audit aimed at 55–57 s; the film has grown 6 s since. **D4: trimmed where needed**, holds only. | all | 5 |

### 1b. From the two outside audits (triage of 21 Dec)

| # | Note | Verdict | Where it goes |
|---|---|---|---|
| A1 | v13 audit P0: the 1/5 shows before "Still one star." | **Kept as is** (Tomas 21 Dec: "1/5 before reveal"; his 28 Nov pick that 6.4's close-up carries the 1/5 stays) | locked, D0 |
| A2 | v13 audit P0: cut Pam's "Some post. Others find." | **Kept** (Tomas 21 Dec: "paliekam PAM rule"; the series' "Some… Others…" runner) | locked, D0 |
| A3 | English audit: platform-safe alternative to the phallic site plan | **Kept as is, no alternative cut** (Tomas 21 Dec: "keep the plan") | locked, D0 |
| A4 | v13 audit P1: open on a ★☆☆☆☆ card at 0.5 s | **Not taken:** a sign joke; the series rule is a physical joke at 0:01, which v14+ already has | — |
| A5 | v13 audit P1: the missing bay 7 (darken the rest, raise the slot's contrast, hold 6–8 drawings, keep the red ring round 7) | **Taken** (a hold, not a cut) | 5, 6 |
| A6 | v13 audit: trim the number-writing (now about 5–6 s, 0:49–0:54) | **Taken** (holds only) | 5 |
| A7 | English audit: "Customers access", clipped robot audio | **Not taken:** the line is "Customer success." (ASR 3/3); the robot's "h-human" is Tomas's pick (26 Nov); takes are never cut or spliced | — |
| A8 | English audit: "I like it" at the end | **Not taken:** no such line exists (the 17 spoken lines are in section 3); misheard | — |
| A9 | English audit: the pocket reveal is rushed | **Already met in v31** (0:34–0:42, about 8 s); only A5's hold remains | 5 |

**What correlates** (`CLAUDE.md`, outside reviews): three causes sit behind most rows. (1) The film was checked
shot by shot from v14 to v31 and never as a whole, so F3, F4, F12 and A6 grew unseen. (2) It is built as 31 stacked
layers patching shared modules by their source text, so a change elsewhere (F1) and in the shared speech code (F2)
breaks it silently. (3) The front desk's cameras set their own sizes per shot, so F7 and F8 recur. The move to a new
scene file in the canon room (section 2) answers (2) and (3); stage 7's whole-film test answers (1).

## 2. The move: what the canon says

The new office is the canon room *The Blueprint* (uptimez `src/bp_set.py`, 960×540 world, F 400, planes
BACK 418 / MID 458 / FRONT 500), seen in 9:16 through animator `src/pt_room.py` `view(c, cx, cy, z)`.
`series/front-desk-set.md` already records E16's move there (14 Dec: Pam "sunk into the counter", S6 zooms lost
the room). Rules that follow from the three films already moved:

1. **A new scene file in the canon room, not a 32nd layer over v31** (HC D1). This also ends F1: v32 does not run
   through `cs_film_v14…v31`.
2. **Sizes** from `characters/uptimez-team-lineup.png`, scaled by depth (Day One v4, HC D6). The Client is a head
   taller than Don. Measured, not eyeballed (lesson 69).
3. **Locked pieces are not moved:** Pam's desk, the CEO door (888), the front door and its blind, the FILES
   cabinet, the logo at (330, 18). People and new props move around them (Tomas 9 Dec: "nelaužom sprendimų").
4. **Props come from the latest frames of the episode before** (`CANON.md`, Props): First Search v39 (20 Dec).
   Before stage 3 the table in stage 2 is filled in.
5. **Hands:** the canon rules page first, at every hand change. The Client's and Sofía's hands come from the
   Gemini libraries (`pic_hands/client_gemini`, `sofia_gemini`, the cast library), never coded or improvised
   (Tomas 19 Dec). The robot has only the canon rest and gripper (Tomas 9 Dec).
6. **The inserts are not redrawn** (phone screens, the AI site plan, the taped plan, the contact, the pen): only
   their holds change (F4, A5, A6). Every shot that shows the room is redrawn in it.
7. **Marks, cameras and the set gate** the way E16 did it: the episode's own `MARKS` and cameras in a
   `rv_set_bp`-style module, `set_gate` run with those marks, every walk listed.

## 3. Changing and staying

**Changing:** the room; every room shot's framing and camera; the sizes; the room shots' hands (canon and Gemini);
inserts' hold lengths; the crumpled printout; the loop's seam (frame 0 through the same code);
bubbles re-placed through `speech.draw` in the series look (`speech.series_look()`); badges per D2; the cover;
the folder's docs.

**Staying (protect, section 7 adds the five beats):**
- The story and the order of its beats; the 0:01 gag's mechanics (Tomas's v14 pick); both "Approved."; the AI site
  plan exactly as drawn; the taped plan and bay 7; the 1/5 shown before "Still one star." with 6.4's close-up;
  Pam's line; the update screen; Don clutching his phone at the end.
- THU 11 for the post and the call, the page tearing to FRI 12 before the Client walks in (Tomas 21 Nov).
- The voices: `src/cs_voices/film_v11` (`takes.json`), dry, **never cut or spliced**; only silence at the ends
  is trimmed (Tomas 17 Dec). The robot's effect only on the robot. The music: sparse vibes of *The Onboarding*
  (option A, 21 Nov), cuts at story points.
- v31 and every older version stay in the folder and in `src/` as they are.

The 17 spoken lines (v31 times, from `one_star_rough_v31_timing.json`; all 18 takes checked at stage 0: length and rate match `takes.json`):

| Shot | Who | Line | v31 |
|---|---|---|---|
| 1.2 | Client (over the post) | Paid $999. They lost my blueprint. My lawyer will call. | 1.42–6.24 |
| 1.4r | Robot | Reply drafted. Human approval required. | 6.25–8.62 |
| 1.4d | Don | Approved. | 8.82–9.54 |
| 1.4b | Don (reads the reply) | Stupid human. | 11.00–12.17 |
| 2.1 | Don | Let's fix this together. | 13.50–15.00 |
| 2.2 | Client | Nine o'clock. Your office. | 15.52–17.21 |
| 3.1r | Robot | Blueprint generated. Human approval required. | 17.85–20.29 |
| 3.1d | Don | Approved. | 20.45–21.17 |
| 3.3 | Don | Recovered. | 25.50–26.34 |
| 3.5 | Client | Is this a joke? | 30.33–31.41 |
| 4.1p | Pam | Wait. | 33.67–34.25 |
| 4.2p | Pam | Check your pocket. | 38.20–39.28 |
| 4.4 | Robot | The result was obtained by a h-human. | 43.33–45.51 |
| 5.1 | Client | Your number. | 46.92–47.73 |
| 5.4d | Don | Customer success. | 54.58–55.94 |
| 6.3p | Pam (her comment) | Some post. Others find. | 61.67–63.36 |
| 6.5 | Sofía | Still one star. | 63.88–64.76 |

(`takes.json` also holds Sofía's "He's not looking at you." (5.4s), which v31 does not use; it stays unused unless
Tomas says otherwise.)

## 4. Decisions (stage D)

D0–D4 are picked (21 Dec). D1–D5 were Tomas's; each option says which canon page or lesson it rests on. His letter is copied into
the last column and the stages below are edited to match before stage 0 starts.

| # | Decision | A | B | Rests on | Pick |
|---|---|---|---|---|---|
| D0 | Pam's line, the 1/5 before the reveal, the site plan | kept as they are | — | Tomas 21 Dec | **locked** |
| D1 | Continuity: `front-desk-set.md` says the front desk "stays the room for episodes 10–15". | Move One Star alone | All remaining episodes on the front desk move to the canon room | `front-desk-set.md`; Day One (1) and HC (6) already moved | **B** ("kelsim visas likusias serijas"). One Star is the first; its room module (`os32_set.py`) is written so the next episodes can take it; `front-desk-set.md` changes once the last one has moved. Each other episode is its own branch and its own plan (rule 13). |
| D2 | Name badges | Off on every person (the 17 Dec rule) | Kept | series rule 17 Dec | **A** ("vardų ženkliukus nuimsim") |
| D3 | Mom in the 0:01 wide | At her canon mark `MOM (778, BACK)` behind the desk | Not in this episode | script v18: no line, her nod to Pam cut ("nobody who hadn't seen ep 10 knew who she was"); she is only dressing in the wides | **B** (Tomas: "jei ne [vaidmens], galim ir nerodyti"; she has none) |
| D4 | Length | Trim holds where needed, nothing cut | Keep ~67 s | v13 audit (55–57 s); Tomas 16 Dec | **A** ("trumpinam, kur reikia") |
| D5 | ~~The 0:22 door shot~~ | — | — | dropped: F5 withdrawn (the roll gag) | — |

## 5. Rules that hold at every stage

1. A question from Tomas is answered, cause first; no code is touched (work order 1).
2. Before any change, one line: "Keičiu: X. Visa kita lieka." Other faults are reported, not fixed (work order 2).
3. Nothing is rendered as video before his word. A changed drawing is shown as a PNG first.
4. Before any still is sent: the whole frame looked at as a viewer at full size and at 270 px, with the
   checklist under it: every character has a head, two arms, two hands (hidden only behind a named object);
   nothing cut at the frame's edge; nothing over a face; characters big for a phone; no quarter crowded and the
   rest empty; nothing in the bottom dead zone that matters (work order 4; Tomas 17 Dec).
5. A gate that fails is a stop: `speech_gate`, `set_gate`, the canon hand checks (`cs_grips`, `phone_gate`,
   GV/GP/GD/GH in `gates_os.py`), the dead-zone check, `props_selftest`. Nothing failing is sent, even with the
   faults listed. A passing gate is not the proof; the frame is (work order 5).
6. Hands: before every hand change, read `docs/rules-hands-and-phones.md` in uptimez main and this film's
   hand-jobs table, and list the lessons that apply, with numbers, in the reply. One hand per wrist, the rig's own.
   Thumb up on a raised hand with the elbow down. Elbows never broken, no arm across its own body.
7. Props, rooms, sizes and holds are looked up in the canon, never invented. A new prop, or a known prop in a new
   state, gets a prop sheet (the thing, its black silhouette, in the shot at full size and at 270 px) and his
   approval before it enters a shot.
8. No joke stands on sound. Every beat reads in the picture.
9. How a line is shown (bubble or card) is his decision; ask before changing it.
10. Two failed tries at one spot: stop, bring options with pictures. No third try without his word.
11. Choices are based on the canon and the lessons, named; no recommendation of my own against them.
12. Commit only after his "tinka", on the branch. Merge only on his word. Renders (.mp4) are never committed and
    `.gitignore` is never bypassed.
13. This film only. A fault seen in another film is written into section 9, not fixed.

## 6. The stages

Every stage has the same shape: **Entry**, **Do**, **Checks** (each tried first on a planted fault), **Out**,
**Stop** (what Tomas gets and what his word unlocks), **If it fails**.

### Stage 0. Branch, harness, v31 reference, lessons, voices

**Entry:** stage D done (D0–D4 picked 21 Dec).

**Do**
1. Branch `uptimez-one-star-v32` from animator main; confirm main holds the last merged work
   (`git merge-base --is-ancestor`). `python3 tools/canon_sync.py` exits 0 (its `--plant` must catch).
2. **The v31 reference (F1).** v31 is rendered once with a read-only shim that matches the new indentation of
   `client_ob.client`'s shoulder (not committed; this is how the 21 Dec audit render was made; the render is
   byte-identical twice, md5 `d9a4d5e3…`). Committed: `regress32/v31_reference.json` (35 shots with drawings, times
   and room/insert, the 17 lines' times, the gate results). Not committed: the 1 fps sheet and the per-shot sheet
   (contact sheets). v31 itself is not rebuilt or edited.
3. **Regression harness** `src/os32_regress.py` (as built), `hc_regress.py`'s pattern:
   - FILES: the md5 of every tracked code and text file at the baseline (by content: the clone is shallow);
     `ALLOWED` lists the canon pull of 21 Dec.
   - FRAMES: the approved films already drawn in the canon room: HC v12 (`hc_scenes.shot_frame`, shots 3, 6, 9,
     12, 16, 21) and E16 board v4 (`rv_board4.still`, 1.4a, 1.6, 4.2, 5.9), each in a fresh process.
   - LEAK: the same stills after importing `os32_set` / `os32_scenes` and drawing one of their frames
     (`regress_touch()`), once they exist.
   - CANON: `canon_sync`, `canon_sync --behind <uptimez>`, the canon self-tests.
   - `plant`: `kit.ellipse` left patched (FRAMES), `client_ob.py` edited (FILES), `canon_sync --plant` (CANON):
     all three must be caught.
4. **Lessons page** `one-star-migration-lessons-v1.md` (`CLAUDE.md` "Before writing any code" 1), sent to Tomas
   before building: every rule that applies, with line numbers: `docs/lessons.md` (Openings and loops; the 0:01
   joke and the loop; 1, 8, 21, 35, 51, 52, 56, 57, 59, 63, 68, 69, 70), `happy-compliance-lessons-v1.md`, the
   `the-review` board lessons (E16 in this room), `docs/rules-loops.md`, `rules-motion.md`, `rules-sound.md`.
   Hands, bubbles and legs are not copied into it: their rules pages are the source (`CLAUDE.md` 4–6).
5. **Pin the reference:** propose the tag `uptimez-one-star-v31` on main's commit (`CLAUDE.md`: approved versions
   pinned by tags); it is pushed only on his word.
6. **Voices:** confirm the 17 takes in `cs_voices/film_v11` load and match `takes.json` (length, md5). Kokoro is
   not needed; no new recording without his word.

**Checks:** harness green, its plant red; canon sync green and its plant red; takes all present.

**Out:** `src/os32_regress.py`, `customer-success/regress32/baseline.json`, `one-star-migration-lessons-v1.md`,
the v31 reference sheet.

**Stop 0:** the baseline report, the lessons page, the voices answer.

**If it fails:** another film that does not rebuild to its own bytes is reported (section 9), not fixed.

### Stage 1. Protect list

**Entry:** stop 0.

**Do:** write the five beats that make this episode, and run the series check G0 against `STORYLINE.md` (two wants
that collide, one mechanism, one iconic image, status moving, the loop). Draft for his correction:
1. 0:00: the phone leaps out of Don's hand at the buzz, bounces off the robot, the robot catches it, 1/5 on its
   visor; Don's shock → relief → horror.
2. Don approves the machine twice without reading: "Stupid human." 🤡, then the AI site plan.
3. The SITE PLAN · RECOVERED BY AI · 99% CONFIDENT (twelve garages for a man with ten, the silhouette) → "Is this
   a joke?" and the throw.
4. Pam's taped plan with the hole at bay 7 → "Check your pocket." → the 7 in his own hand → HUMAN.
5. "Customer success." / "UPDATE: Pam found it." / "Still one star." → Don clutching his phone, back to 0:00.

**Stop 1:** the list. From here on every cut or change is checked against it.

### Stage 2. The room

**Entry:** stop 1.

**Do**
1. Read again `the-blueprint/set-16x9.md` and `src/bp_set.py` (uptimez), and in animator `pt_room.py`,
   `day1_bp_room.py`, `hc_scenes.py`, `rv_set_bp.py` (`MARKS`, `CAMS_V3`), `rv_props2.py`. Name what is reused.
2. **Episode 11's state of the room:** the OUR FIRST CLIENT portrait on (healed: First Search v39 ends with it
   whole); the shredder at `SHRED_AT` (Pam found the strips there); no Mom (D3 = B), her desk mark empty; Don's office glass with blinds
   behind Pam's desk; the front door, the ficus.
3. **Props table** (`CANON.md` rule): prop → First Search v39's function and flags → One Star v32's. At least: the
   portrait, the wall calendar, Don's phone, Pam's phone, Sofía's clipboard, the robot (HR desk robot, visor
   screens), the printer roll, the taped plan, strip 7, the AI site plan, the HUMAN sign, mugs (`da_cups`).
   A retired function fails `props_selftest`.
4. **Prop sheets**, one PNG each (the thing, black silhouette, in a shot at full size and 270 px):
   - **the wall calendar** in the canon room (new in this room): THU 11, the tearing page, FRI 12; drawn from the
     series' one calendar (First Search's drawing, right of the portrait, Tomas 21 Nov);
   - **the crumpled printout** (F6): blue blueprint paper, white edges, a fold line, readable as paper at 270 px;
   - the printer roll as it runs across the floor and bumps the front door (3.2);
   - the taped plan's empty bay 7 slot (A5: the rest darker, the slot's contrast up, the red ring round 7).
5. **Top-down plan** `os32_plan_v1.png`, solved in world units (960×540): marks and floor lines for Don, the
   robot, Pam (her desk, BACK 418), Sofía (no Mom: D3 = B), the Client's way in from the front door. Walks listed as
   `SET_WALKS`.
6. **Cameras:** each v31 room shot mapped to one setup in the room (three sizes only, ×1.5 / ×2.5 / ×3.5, as
   Day One v4), written in `src/os32_set.py` with `MARKS` and `CAMS`. The 0:01 wide gets a size where the figures
   are big for a phone (F7).

**Checks:** `set_gate` with v32's marks (its plants fail first); every locked still of `bp_set` rebuilds byte for
byte (a canon switch, if any, is off by default).

**Out:** `src/os32_set.py`, `os32_plan_v1.png`, the prop sheets, the props table in this page.

**Stop 2:** the plan, the prop sheets, one still per camera with the room only.

### Stage 3. Cast in the room, hand-jobs table

**Entry:** stop 2.

**Do**
1. Every character at its mark at the line-up's height, scaled by depth; the Client a head taller than Don.
   One still per camera with the cast at rest.
2. **Hand-jobs table**, in this page (section 7b), not an episode hands file (`CLAUDE.md` 4): one row per shot
   where a hand works, naming its row on `rules-hands-and-phones.md` (`canon_enforce.job("…")`) before drawing. The job (phone v4c grip, the
   catch, the toss back, pointing at the visor, holding the printout, the throw, the STOP palm, the pocket, the
   strip held up, the pen, the phone at the counter, both hands clutching the phone), the canon row or Gemini cell
   it uses, the source file. A job with no row becomes a new row on the rules page first. Pam's "Wait." gets the STOP palm Tomas picked (F10); her counter phone hand is checked
   at 270 px (F10).
3. No name badges on anyone (D2 = A).

**Checks:** the canon hand checks, `phone_gate`, the elbow gate; the PNG against `rules-hands-and-phones.md`.

**Out:** the cast stills, section 7b filled in. Arms: `da_layouts.ELBOW_RULE` and `da_hand_gate.ARM_RULES` on;
a hands sheet and two cold viewers on arms before stage 7 (`CLAUDE.md` 4b).

**Stop 3:** the stills with the checklist under each; his word on the table.

### Stage 4. The 0:01 joke and frame 0 in the room

**Entry:** stop 3.

**Do:** v14's opening (phone leaps, bounces off the robot, the catch, 1/5 on the visor, Don's three faces) staged
in the room; a 10 fps strip of 0.0–1.6 s. Frame 0 complete (no flash, nothing scaling in), held ≥ 0.4 s before the
camera moves; the last shot's last drawings lead into it, drawn through the same code (F9, lesson 57). Diff
frame 0 against the last frame.

**Checks:** the 0:01 rule (the joke physical, landed by 1.0 s); `loop_gate`.

**Out:** the strip, the seam pair.

**Stop 4:** the strip and the seam pair.

### Stage 5. Shot list and board

**Entry:** stop 4.

**Do**
1. Shot list `one-star-shot-list-v32.md`: every shot with its camera, its marks, its line, its length, and the open
   list rows (section 1) it closes.
2. Timing: the line timings of v31 stay; only holds change, trimmed where needed (D4). Inserts (F4): each screen
   held only as long as it takes to read at phone size, with a body reaction cut against each screen beat; the
   number-writing trimmed (A6); the missing bay 7 held 6–8 drawings (A5).
3. Composition per shot (F7, F8), gate G3: characters big, nobody cut at an edge, no crowded quarter; faces and
   every story prop (declared with `of_set.protect()`) out of the dead zones (y > 720; x > 470 between y 380 and
   860, at 540), measured where the rig drew them; the board looked at under the mock app overlay.
4. Bubbles through `speech.draw` (series look), each place named from `rules-bubbles.md`'s table before drawing;
   `avoid=` given the frame's signs, story props, hands and `speech_gate.RAIL`; 2.1's bubble inside the safe area
   (F2). Lines go where both speakers are in frame (lesson 266).
5. The 1/5 stays where it is (D0); the board is checked against the protect list.
6. The board: one frame per shot, at full size and at 270 px.

**Checks:** `speech_gate`, `set_gate`, the dead-zone check, `props_selftest`, the hand checks, all with their plants.

**Out:** the shot list, the board PNGs.

**Stop 5:** the board and the closed rows of section 1.

### Stage 6. Motion strips

**Entry:** stop 5.

**Do:** 10 fps PNG strips of every shot with motion; drawing-by-drawing strips of the quick moments: the catch,
the throw and the hit, the strip out of the pocket, the pen, the toss of the phone. Takes: anticipation, accent,
settle, hold ≥ 0.5 s (lesson 21). Secondary motion from v24–v26 kept (push-ins, shakes, the whip, the visor
close-ups) where its shot still exists.

**Out:** the strips.

**Stop 6:** the strips. His word unlocks the first video.

### Stage 7. Rough cut 540 with sound, cold viewers, the sound test with people

**Entry:** stop 6.

**Do**
1. Render 540 with the v31 mix rebuilt to the new holds (voices untouched, dry; music cut at story points; the
   sound runs through the seam, no dead stop).
2. All gates; −14 to −16 LUFS and true peak ≤ −1 dBTP on the final AAC. Each take checked with silence after it
   inside the mix ("Check your pocket." was once heard as "pocketer"). Speech: Whisper on every line in the final
   mix if it runs here; otherwise Tomas checks by ear, as on Day One v4, and the page says so.
3. **Cold mute test of the whole film** (lessons 27, 35, 51): two fresh viewers, numbered sheets at 4 fps plus
   270 px sheets at 2 fps, plus strips of the quick moments; the same questions every time (what happens, whose is
   it, what changed, who sides with whom, what is the last image, does it loop) and a second round on the weak
   frames. Viewers are a smoke test; Tomas is the judge (lesson 65).
4. **The sound test with people** (pending since 26 Nov): Tomas's call, with this cut.

**Out:** `one_star_rough_v32_540.mp4` (not committed), `cs_cold_test_film_v3.md`.

**Stop 7:** the cut, the cold-test page, the gate report. At most one fix round for shared misreads before stop 8.

### Stage 8. Master 1080, cover, docs, merge

**Entry:** stop 7.

**Do**
1. Native 1080×1920 (render at 2× device scale), 30 fps, BT.709, the expected frame count; QA per `CLAUDE.md`.
2. Cover through `/cover`: one emotion, one conflict, one object, few words, warm gold-and-red title (not green).
3. Docs: the series README's episode 11 entry (v32), `customer-success/` version notes, the ledger,
   `front-desk-set.md` per D1, new lessons into `docs/lessons.md` (in English).
4. Commit the code and docs (no .mp4), push the branch; merge only on "suliek".

**Out:** the 1080 master (not committed), the cover, the docs.

**Stop 8:** the master, the cover, the PR.

## 7. Protect list (stage 1, draft for Tomas, 21 Dec)

Five things that make the episode. From here on every cut, trim, Runway take or redraw is checked against them; a
change that weakens one is his call, not mine.

| # | Beat | The picture that must stay | v31 | Carried in v32 by |
|---|---|---|---|---|
| P1 | **0:00 the phone gag** | Don's phone leaps at the buzz, bounces off the robot, the robot catches it, ★ 1/5 on its visor; Don's shock → relief → horror; landed by 1.0 s | 1.1, 0.0–1.3 s | code (stage 4); Don's two rowless poses (OS-D3, OS-D4) |
| P2 | **"Approved." twice, unread** | Don approves the reply ("Stupid human." 🤡) and then the AI plan, both without looking: the same gesture, the same word | 1.4, 3.1 | D-point, OS-D5; the robot's HUMAN APPROVAL cards |
| P3 | **The AI site plan → "Is this a joke?"** | SITE PLAN · RECOVERED BY AI · 99 % CONFIDENT, the drawing as it is (D0); his slow read, the red rising, the crumpled ball | 3.3–3.5b | the insert as drawn; R4 (the crumple); the throw in code |
| P4 | **Pam's taped plan, bay 7, his own pocket** | Pam stops him at the door ("Wait."), the taped plan with the hole at 7, "Check your pocket.", the 7 in his own hand fills the hole, HUMAN | 4.1–4.4 | R3 (his turn to the door, Pam in his way), R5 (the pocket), K1, OS-P1, the inserts |
| P5 | **Still one star, and the loop** | "finds things" saved; "Customer success."; UPDATE: Pam found it. with the 1/5 above it (D0); Pam's "Some post. Others find." (D0); Sofía: "Still one star."; Don clutching his phone → frame 0 | 5.1–6.6 | OS-C4/C5, OS-P3/P4, OS-D7; the loop seam (F9) |

**G0, the series check** (`CLAUDE.md` gate G0, against `STORYLINE.md` row 11):

| Check | One Star | Holds? |
|---|---|---|
| Two wants that collide | the Client wants his blueprint (and his money's worth); Don wants the post to go away without fixing anything | yes |
| One comic mechanism | the machine is approved unread, and a human fixes it while the machine and Don take the credit | yes |
| One iconic image | the taped plan with bay 7 filled by the strip from his own pocket | yes |
| Status moves in every scene | the Client up (the post, the threat) → Don down ("Is this a joke?") → Pam up (she finds it) → Don "up" in his own eyes ("Customer success.") while the rating stays down | yes |
| The image loops while the story advances | Don's phone: buzzing at 0:00, clutched at the end; THU 11 → FRI 12 | yes (the seam is F9) |
| The first joke is physical and lands by 0:01 | the phone off the robot, the catch, 1/5 on the visor at 0.8 s | yes (v31); kept |
| It works on mute | last whole-film cold test: rough v5 (21 Nov) | **to prove at stage 7** (F3) |

Continuity with the series (`STORYLINE.md`): picks up after episode 10's "See you in court."; the portrait healed;
the strip in his pocket from episode 9; Friday the 12th; the Client keeps Pam's number (episode 12 on). Episode 10
is still on the front desk when v32 ships (D1: it moves later).

## 7b v2. Hand-jobs table for v32 (stage 3, 21 Dec; Tomas "proceed" 15:44)

Supersedes the draft below: each v31 shot now has its v32 camera, every job is checked against the rules page by
`canon_enforce.job()` (`src/os32_hands_table.py`, the table as data; a name that is not a row stops the script), and
the Client is drawn with **`client_ob`** (K1 was cut on `client_ob` "stand", `ctm_big_hands`; the draft's "v32 draws
the Client with `client_ps`" was wrong: `client_ps` is episode 14's oily Client, as section 7d found). **Tomas 21 Dec 15:49-15:50:** the robot's HR plate and Pam's lanyard stay; the table "tinka"; the Client **A by the
canon** (E16's 238/230). After an outside camera audit (8/10), 2a v4: the solver measures each drawn figure (`BOX1`,
`SHOULDER1`), the OTS holds the shoulder at 20-25 % and Don's face at 60-65 % across (its final foreground is the
Client's back, OS-CB1), no object shows a sliver at an edge (< 50 %), close-ups 5 % wider, a flat contact shadow under
Don and Pam (their rigs draw none), Sofía (343, MID) and the robot (410, 420) apart in WIDE (WIDE stays: zooming in
cuts the logo or the calendar; Don's home stays; the DON two-shot stays). Name badges are
off for everyone (D2: `os32_cams.NOBADGE`); the robot keeps its HR plate (its part, not a name card) and Pam her
lanyard, pending Tomas. The line-up sheet `os32_lineup.py` shows the Client at E16's 238/230 of Don (A, what the
cameras use) beside "a head taller" (B, the concept pages and rule 2 above): they disagree, Tomas picks.

| v31 shot | v32 camera | Who | Hands do | Job (rules page) | Source | Id |
|---|---|---|---|---|---|---|
| 1.1 open | WIDE, DON | Don | his phone in one hand, the other hanging | `phone_grip` + `quiet` | NEW (LIB Don D1 + phone) + CUT D-stand | OS-D1 |
| 1.1 (0.4) | DON_CU, DON | Don | both arms thrown up in shock | **no row** | ROW (silhouettes, 2 cold viewers, a new row) | OS-D3 |
| 1.1 (0.6) | DON | Don | relief: a hand to his chest | `palm` | LIB Don D9 | OS-D2 |
| 1.1 (1.0) | DON_CU, DON | Don | horror: hands on his head | **no row** | ROW (as OS-D3) | OS-D4 |
| 1.1, 1.4 | DON, ROBOT_CU | robot | catches the phone, holds it up, tosses it back | robot (code) | CODE (robot gripper, canon) | - |
| 1.4 | DON | Don | a raised finger to the visor, the other hanging | `point` + `quiet` | CUT D-point | D-point |
| 2.1 | DON | Don | phone at his chest, the other hanging | `phone_grip` + `quiet` | NEW (phone) + CUT D-stand | OS-D5 |
| 3.1 | DON | Don | points at the robot, then hangs | `point` + `quiet` | LIB Don D6 + CUT D-stand | OS-D6 |
| 3.2 (R1) | DOOR, WIDE | Client | walks in, hands at his sides | `quiet` | CTM 2.1's walk (ctm_walk21: the rig's K1 on top), checked at stage 6 | R1 |
| 3.2 | SOFIA, WIDE | Sofía | the clipboard at her hip, the other hanging | `clutch` + `quiet` | NEW (the HR-card paint's method, E16 2.5) + CUT S2 | OS-S1 |
| 3.3 | OTS | Don | holds the printout up by its top corners | `board_two` | NEW (the printout in os32_printout's look) | OS-D7 |
| 3.4 | insert | Client | a finger traces the plan | `point_t` | CODE (point_t) | - |
| 3.4b | CLIENT | Client | holds the printout's lower edge in both hands | `clutch` + `clutch` | NEW | OS-C2 |
| 3.5 | CLIENT, CLIENT_CU | Client | the crumpled ball (B+) raised in a fist, the other hanging | `fist` + `quiet` | LIB Client D11 (the arm) + NEW (the ball in the fist) | OS-C3 |
| 3.5b | DON | Don | hands hanging, hit | `quiet` | CUT D-stand | D-stand |
| 4.1 | AT_DOOR | Pam | STOP palm raised, the roll to her chest in the other | `palm` + `wrap_palm` | LIB Pam G5 + NEW (the roll) | OS-P1 |
| 4.2b | AT_DOOR | Pam | points down at his pocket | `point` | LIB Pam D7 | OS-P2 |
| 4.2b | AT_DOOR | Client | one hand in his pocket, the other hanging | `quiet` | CUT K1 | K1 |
| 4.3a | CLIENT_CU | Client | pulls the torn piece (TEAR7) out of his pocket | `pinch` | NEW (close) | OS-C4 |
| 4.3s | insert | Client | holds the torn piece up | `clutch` | NEW (the piece = os32_printout.piece7) | OS-C5 |
| 4.4 | AT_DOOR | Pam | hands hanging | `quiet` | CUT P-D1 (os32_pam_hands) | P-D1 |
| 4.4 | AT_DOOR | robot | holds the HUMAN sign on its pole | robot (code) | CODE (robot gripper, canon) | - |
| 5.1 | AT_DOOR | Pam | her phone in one hand | `phone_grip` + `quiet` | NEW (phone) + CUT P-D1 | OS-P3 |
| 5.1 | AT_DOOR | Client | his phone held out | `phone_grip` + `quiet` | NEW (phone) | OS-C6 |
| 5.2 | insert | Pam | writes the number on the tape | `pinch` | CODE (pinch v9.1, the pen) | - |
| 5.3 | insert | Client | taps SAVE | `tap_insert` | CODE (tap_insert v10) | - |
| 5.4c | WIDE | Don, Pam | hands hanging | `quiet` | CUT D-stand, CUT P-D1 | - |
| 6.1 | CLIENT | Client | phone at his chest, thumb typing | `phone_grip` | NEW (as OS-C6 if the pose is the same) | OS-C6 |
| 6.2 | insert | Client | taps the update | `tap_insert` | CODE (tap_insert v10) | - |
| 6.3 | DESK | Pam | turns her phone face down on the desk | `palm` | LIB Pam D16 (hands flat on a table) | OS-P4 |
| 6.5 | SOFIA | Sofía | arms hanging, the clipboard under her arm | `quiet` | CUT S2 + NEW (the clipboard) | OS-S2 |
| 6.6a | DON, DON_CU | Don | the phone clutched in both hands at his chest | `phone_grip` + `phone_grip` | NEW (Sofía A7's two-hand hold as the reference) | OS-D8 |

**Count:** 17 Gemini paints to make (OS-C2, OS-C3, OS-C4, OS-C5, OS-C6, OS-D1, OS-D2, OS-D5, OS-D6, OS-D7, OS-D8, OS-P1, OS-P2, OS-P3, OS-P4, OS-S1, OS-S2); 5 poses from existing cut-outs (D-point, D-stand, K1, P-D1, S2); 2 jobs without a row (OS-D3, OS-D4); inserts and the robot in code.


## 7b. Hand-jobs table (draft, 21 Dec: v31's hands against the canon)

The work list built from this table (Gemini paints, the Client's back, Runway for his entrance and exit) is
[`one-star-assets-v32.md`](one-star-assets-v32.md).

Tomas, 21 Dec: "dabar reikia paimti mūsų kanoną ir peržiūrėti rankas", "mes turėjome pilną rankų sugeneruotų su
gemini". Read first: `HANDS.md` step 0, the rules page's Jobs table (uptimez main `b411555`), uptimez
`docs/cast-pose-library-v1.md`, `docs/sofia-pose-library-v1.md`, `pic_hands/e16_pose_rows/index.md`.

**What changes for every shot:** the Client's, Sofía's, Don's and Pam's hands come from Gemini paints, one paint per
rig **pose**, laid in the rig's own coordinates (E16's way, `rv_gemini_work.py` work frames, `ctm_big_hands.py`'s
cut-out). v31 draws every hand in code (`of_cast` grips, `hands_v4` v4c phones, `hands_ps`). The Client's existing
paints (C1, K1) were made on **`client_ps.client`**, not on v31's `client_ob.client`: v32 draws the Client with
`client_ps`, which also ends F1 (`client_ob`'s shoulder). The robot keeps the canon rest and gripper (code).
Inserts keep their coded canon rows (`point_t`, `tap_insert` v10, `pinch` v9.1): they are rows with functions.

Source column: **CUT** an existing Gemini cut-out of the same pose (re-laid on v32's rig, checked on the still);
**LIB** a library cell to paint from on v32's own work frame (a reference, never cut out); **NEW** no cell: a new
Gemini paint on the work frame; **ROW?** no canon row for the job: silhouette test and a new row first (section 0.2).

| v31 shot | Who | Hands do | Canon row | Source for v32 |
|---|---|---|---|---|
| 1.1 (0.0–0.4) | Don | the phone in one hand, the other hanging | `phone_grip` + `quiet` | LIB Don D1 + NEW (phone) |
| 1.1 (0.4–0.9) | Don | both arms up in shock | — | **ROW?** (arms thrown up) |
| 1.1 (0.6) | Don | relief: hands to his chest | `palm` on the chest | LIB Don D9 |
| 1.1 (1.0) | Don | horror: hands on his head | — | **ROW?** (hands on the head) |
| 1.1, 1.4 | robot | catches the phone, holds it up, tosses it back | robot gripper | code (canon) |
| 1.4 | Don | his raised finger to the robot's visor, the other hand hanging | raised `point` | **CUT D-point** (E16: "points one index finger up toward the robot's screen, not touching it") |
| 2.1 | Don | phone at his chest, the other hanging | `phone_grip` + `quiet` | NEW (phone) + CUT D-stand |
| 3.1 | Don | points at the robot, then hangs | `point` level + `quiet` | LIB Don D6 + CUT D-stand |
| 3.2 | Client | both hands hanging as he comes in | `client_hands` / `quiet` | **CUT C1** |
| 3.2 | Sofía | the clipboard at her hip, the other hanging | `sheet_hold` (lower edge, hip) + `sofia_hands` | the HR-card paint's method (*Approved.* 2.5, 6.8) + **CUT S2** |
| 3.3 | Don (over the Client's shoulder) | holds the printout up in two hands | `board_two` | NEW (Don, two hands on the sheet's top corners) |
| 3.4 | Client (insert) | finger traces the plan | `point_t` | code row |
| 3.4b | Client | holds the plan's lower edge in both hands | `clutch` ×2 | NEW (Client) |
| 3.5 | Client | the crumpled printout raised in a fist, the other hanging | `fist` (raised, thumb toward the head) + `quiet` | LIB Client D11 (the arm) + NEW (the ball: F6's prop sheet first) |
| 3.5b | Don | hands hanging, hit | `quiet` | CUT D-stand |
| 4.1 | Pam | STOP palm raised (F10), the roll held to her chest in the other | `palm` raised + `wrap_palm` (a stick to the chest) | LIB Pam G5 (stop) + NEW (the roll) |
| 4.2b | Pam | points at his pocket | `point` (down) | LIB Pam D7 |
| 4.2b | Client | one hand in his pocket, the other hanging | `client_hands` (K1: pocket, thumb out) | **CUT K1** |
| 4.3a | Client (close) | pulls strip 7 out, holds it | `pinch` / `clutch` on the strip | NEW (Client, close) |
| 4.3s | Client (from behind) | holds strip 7 up | `clutch` raised, seen from behind | NEW |
| 4.4 | Pam | hands hanging | `quiet` | LIB Pam D1 |
| 4.4 | robot | holds the HUMAN sign on its pole | robot gripper | code (canon) |
| 5.1 | Pam | her phone in one hand | `phone_grip` | NEW (Pam, phone) |
| 5.1 | Client | his phone held out | `phone_grip` | NEW (Client, phone) |
| 5.1 | Sofía | clipboard, the other hanging | as 3.2 | as 3.2 |
| 5.2 | Pam (insert) | writes the number on the tape | `pinch` (pen) v9.1 | code row |
| 5.3 | Client (insert) | taps SAVE | `tap_insert` v10 | code row |
| 5.4c | Don, Pam | hands hanging | `quiet` | CUT D-stand; LIB Pam D1 |
| 6.1 | Client | his phone at his chest, thumb typing | `phone_grip` | NEW (Client, phone: the same paint as 5.1 if the pose is the same) |
| 6.2 | Client (insert) | taps the update | `tap_insert` v10 | code row |
| 6.3 | Pam (at her desk in the canon room) | turns her phone face down on the desk | `palm` on a flat thing (a hand on a table) | LIB Pam D16 (hands flat on a table) |
| 6.5 | Sofía | arms hanging, the clipboard under her arm | `sofia_hands` | **CUT S2** (+ the clipboard as in 3.2) |
| 6.6a, 6.6 | Don | the phone clutched in both hands at his chest | `phone_grip` ×2 | NEW (Don, two hands; Sofía A7's two-hand hold as the reference) |

**Count:** 5 poses already cut (D-stand, D-point, C1, K1, S2); 7 poses with a library cell to paint from; 10 new
paints; **2 jobs without a row** (Don's arms thrown up, his hands on his head, both in the 0:01 gag); inserts and
the robot stay in code. The pose list is final only after stage 2's cameras: a cut-out serves every shot of its
pose, so poses are grouped then (HANDS.md 6: a held prop's hand changes in every shot or none).


## 7b v3. ROW tests OS-D3 and OS-D4 (21 Dec, Tomas "daryk")

Don's rig (`don_ps`, canon hands `palm`), black silhouettes at 270 px, two fresh cold viewers per round (subagents,
frames only). Sheets: `os32_row_silhouettes_v1.png`, `_v2.png`, `os32_row_test_results.png`.
- **OS-D4, hands on his head (horror): PASS 2/2** with both hands at the top of the head, elbows out, arms
  (-120, -100, 120, 100): "dismay, oh no, disbelief" twice. Lower elbows (hands behind the head) read "relaxed" 2/2;
  one hand on the head read "confused" 2/2. The rig cannot reach the crown (the canon's big head): the hands sit on
  its upper sides; the paint draws them over the head. A new row goes to the rules page (uptimez) once Tomas agrees.
- **OS-D3, arms thrown up in shock: FAIL after two rounds.** Straight up: "surrender / cheer"; a wide V: "celebration"
  2/2; fists by the head: "fist-pump"; palms out at the shoulders with a lean back: "surrender" 2/2; arms flung out:
  "ta-da" 2/2; hands to the cheeks: "shock" 1 of 2, "overwhelmed" 1 of 2. Rule 10 (two failed tries): stop, options
  with pictures (`os32_row_options.png`): A hands to the cheeks, B the whoa palms, C no gesture (a recoil and the face).

**Picked 21 Dec 16:01 (Tomas): C → D4.** D3 = no gesture (the recoil and the face, polished at stage 4: the legs
stay, the torso leans back 6-8° from the waist, the head jerks back, the shoulders up, the arms a little off the body,
the eyes 10-12 % bigger with pupils 20 % smaller, a small round O mouth; a little inertia in the headset and the curl);
D4 = hands on the head, LOCKED (2/2), polish: a clear palm contact, one elbow 3-4° lower, the mouth 15-20 % bigger
than in D3. Timing at 30 fps: 0-2 eyes open, 3-6 recoil, 7-13 frozen, 14-19 hands to the head, 20-22 overshoot,
23-35 hold. A and B archived. C → D4 is tested as the animated sequence, mute, at phone size (stage 4). OS-D3 needs no
paint; OS-D4 is the first Gemini work frame (`src/os32_gemini_work.py`, `gemini32/OS-D4_work.png`, `_prompt.txt`,
`don_D10_ref.png`). Open: the relief beat (OS-D2, the hand to his chest when the robot catches the phone) is not in
this timing.

**Picked 21 Dec 16:37 (Tomas "proceed"):** 0:01 = shock C (no gesture) → relief: the flat hands on the head
(OS-D4 cut `_relief`/`_1`) with the rig's "pleased" face → horror: the fingers dig in (`OS-D4_cut_grip`) with the
"shock" face ("panic" reads angry). One pose carries both feelings; **OS-D2 dropped**. Gemini batch 1 prepared
(`gemini32/gemini_batch1.zip`): OS-D6, OS-P2, OS-C3, OS-P1, framed on the whole gesture (head, every hand, the prop).

## 7b v4. Batch 1 results and the throw 3.5 → 3.5b (21 Dec, Tomas "proceed" 18:41, 18:52)

- **Gemini from my side:** sending fails on Gemini's image tool page (from OS-P2 on), and the plain modes refuse
  or error on an image edit (Neon, Helis, 17:40). Tomas runs the packages in his Chrome; I cut what he sends.
- **OS-D6** (Don points at the robot): cut. The arm crosses the robot (the robot is close): shorten or bend at stage 5.
- **OS-P2** (Pam points at the pocket), **OS-C3** (the Client's fist round the ball): cut, his paints.
  OS-C3 needs a wider cut (`cut_r=23`, opt-in per pose in `os32_gemini_work.POSES`): the fist rises past the arm.
- **OS-P1** (Pam's STOP palm with the roll): open; package in `gemini32/gemini_C3_P1.zip`.
- **The throw (P3, 3.5):** Tomas's Gemini 8-frame sequence → keys 1, 3, 5 on our rig (`src/os32_throw.py`; 6–8
  dropped: a facepalm reads "oops", not anger). K2's fist would not join the strap cleanly (two tries; A/B shown).
  His Gemini video (trash can, thumbs up) is off model: a timing reference only (wind-up behind the ear ~0.8 s,
  release, follow-through ~0.5 s). **Picked (18:33, "darom is sito"): his Runway take made from our K1** (9:16,
  locked, on model, the watch kept): **3.5 = its 1.60–2.45 s** (`src/os32_throw_cut.py`, take
  `gemini32/throw/rw_os32_3.5_throw.mp4`, not committed). **Exception, this shot only:** the Client's hands in 3.5
  are Runway's, not the Gemini cut-outs (HANDS.md step 0); checked at full size: fist, release, two hands per frame.
  The camera is the OS-C3 work frame (321, 356, 3.388), not CLIENT's solve: use it for 3.5.
- **3.5b** (ours, the DON shot, canon hands): the B+ ball x1.5 (7.5 → 11.25, to read at 270 px in a full shot) flies
  in from the left (the Client's side; his eyes in 3.5 look right) in 0.2 s, squashes on the top of Don's head for 2
  frames with impact lines, bounces up and back in 0.2 s; Don's face "shock" from the hit, held 0.3 s. No blink: the
  rig has no closed-eyes face. Clip v1: `gemini32/throw/os32_3.5_3.5b_v1.mp4` (51 frames, 30 fps, silent).

## 7b v5. Batch 2, OS-P1, the 7 piece and 4.3a (21 Dec, Tomas "proceed" 20:07, "1" 20:05, "darom 1" 20:22, "proceed" 20:37)

- **The method that works in Gemini web:** a fresh chat in "Automat." mode, ONE work frame, no reference picture
  (with a reference Gemini redraws the whole character from it: a DON badge, a grey ground). The prompt names the
  person ("the man in the green jacket") and lists what stays. A refused chat stays refused: a new chat each time.
  Tomas pressed send on several (my sends were refused or answered "I am only a language model").
- **Cut** (`os32_gemini_work.cut`, `os32_gemini_batch2.py`): OS-D1, OS-D8, OS-D7, OS-C2, OS-P3, OS-S1, OS-S2, OS-P1,
  OS-C6, OS-C5. Notes: OS-D7's arms are a "W" (the rig pose); OS-S2's clipboard floats at the shoulder (our prop,
  stage 5); OS-P4 stays open (the desk, stage 5).
- **The 7 piece** (Tomas "1"): Gemini read the torn piece as a big white 7 on blue with two strips of tape; it reads
  at 270 px (F6), ours (the plan's drawing) did not. `os32_printout.piece7(..., face="seven")`, opt-in: the TEAR7
  outline kept (it still fits the hole in 4.2), print blue, a white 7, two grey tapes over the left and right edges.
  OS-C5's cut keeps only Gemini's fingers over the piece (skin and its ink, holes filled); the piece is ours.
- **4.3a (OS-C4):** Gemini refused C4 three times; the code try (`os32_c4.py`, C5's hand moved onto the rig) left a
  doubled watch and the hand off the wrist: kept, not used. Tomas then made four Gemini frames (`gemini32/batch2/
  c4seq/C4_01-04.png`). **Exception, this shot only** (as 3.5's take): 4.3a is Gemini's whole frame, the arm
  included; the rig can't reach that arm in 02-04 (35-58 px off) and the piece would leave the pocket. The frames were
  drawn on OS-C5's camera 54 px up: shifted back. `os32_c4_seq.py`: held drawings 04 (0.4 s), 03 (0.2), 02 (0.2), 01
  (0.5), then the cut to 4.3s (OS-C5, ours). The jacket's flap sits higher in Gemini's frames: it jumps at the cut.
  Clip v1: `c4seq/os32_4.3a_4.3s_v1.mp4` (54 frames, silent, not committed).
- Committed: the code, the Gemini sources and prompts. Work frames, cuts and check sheets are rebuilt by the scripts.

## 7b v6. Stop 3: the board, Don's faces, the site plan as one prop (21 Dec, Tomas "proceed" 20:40-21:16)

- **The board** (`src/os32_stop3.py` -> `customer-success/stop3/os32_stop3_board.png`, not committed): every hand job in
  its SHOT camera with the shot's cast on their marks (a cut moved from its work camera to the shot's: a scale and a shift).
- **Continuity fixed:** 4.3a and 4.3s on a new camera `CLIENT_PIECE` (OS-C5's frame; CLIENT_CU showed no hand); R2 starts
  at `client_stop`; R3 = `client` -> `client_turn` (296, two steps to the door), R3b = back to `client_stop` at Pam's
  "Wait." and STOP palm (a turn left there covered Pam: A/B/C tried, `stop3/R3_options.png`); Sofía has her clipboard
  (OS-S1) from frame 0 to the end. **Left for stage 5:** Pam's walks desk -> door -> desk; 6.1's camera and pose (C6 is
  the phone held out, 6.1 is at his chest); the DON frame cuts the phone hand (1.1, 2.1) and 5.1 the Client's; OTS shows
  too little of his back; 1.4's D-point is drawn at rest on the board.
- **Don's faces** (uptimez PR #62, library v2, not merged: the uptimez checkout is on `pr62`): `src/os32_don_faces.py`,
  opt-in `with face(n):` lays a cut on the rig's head (the cut's head box onto the head's 100). Picks
  (`stop3/don_faces_picks.png`): frame 0 and the end 101; the gag 105 > 114 > 115 between the rig's shock and horror
  (stage 4); "Approved." 75/76/77 both times; 1.4b 90; 2.1 81/82/83; 3.3 118; 3.5b 103 > 95; 5.4d 117; 6.6a 119; blink 108.
- **The AI site plan, one prop** (`src/os32_siteplan.py`, two outside reviews 20:56, 21:03): the insert's drawing on A4
  (D0: the drawing and its text as drawn; the review's "stronger shape, 99.9 %" not taken); front (the held copy's white
  lines grown, to read at 270 px), back #C5DCF5 with the drawing 6 % through, and the crumple keys BENT 85 %, CORNER 76 %,
  HALF 65 %, SQUEEZED 53 %, CRUSHED 42 %, BALL 30 % from the sheet itself (folds; facets of the drawing or the back;
  creases flat at 55 % of the outline); `stop3/siteplan_sheet.png`. Don holds the front (A4 portrait, 3.3), the Client the
  back (A4 landscape, under his chin, 3.4b); the ball everywhere (C3's fist, 3.5b) is `ball()`. Gemini's own sheets and ball
  are taken out of the cuts (`os32_gemini_batch2.clean_sheet`; old cuts kept as `_whitesheet`, `_oldball`).
- **Throw v2** (`gemini32/throw/os32_3.5_3.5b_v2.mp4`, not committed): the take's white ball recoloured to the prop's
  (`os32_throw_cut.recolor_ball`: found by its blue label, above the watch only); Don's eyes stay open on the 2 contact
  frames (shut on contact they read as shutting before the ball came, Tomas 21:16), then 103 for 3, then 95.
- The P3 beat stays: the Client's slow read and the red rising (the review's "his face unchanged" not taken).

## 7b v7. Stage 4: the 0:01 joke (22 Dec, Tomas "DON from 0.0", "šokas > 105 > 114 > 115 > siaubas", "darom" 05:39, "daryk" 05:43, "tinka" 05:49)

- `src/os32_gag.py` -> `stage4/gag_strip_10fps.png`, `gag_frames/`, `seam_pair.png` (not committed). One camera, DON, from 0.0.
- **Frame 0 = the film's last frame (6.6a)**: Don clutching the phone at his chest (OS-D8), face 119; the seam pair differs
  by 0 px. The buzz shakes it out of both hands (the D1 frame 0 had the phone cut by the frame's edge, and the DON camera
  cannot move right without cutting the shredder's sign).
- Timing at 30 fps (an outside review 05:41, taken as proposed): buzz f2-5; the jolt f6-7; one arc f8-18 (out to the left
  at chest height, never across his face, slower at the top, an even ~300 degree turn); BONK on the dome f18 (P1 keeps the
  bounce: the review's "the robot's head stays still" not taken); the claw meets it, caught f24 (0.80 s), a dip f25-27;
  his hands rise f24-27; the visor dark f28-29; **the 1/5 at f30 (1.00 s)**, ~25 % bigger, at once; relief 105 f28-39;
  the peek f40-45 (one eye at the robot, still smiling: 105 + 115's screen-left eye, a stand-in for a painted 120);
  114 f46-48; 115 f49-51; the grip and the rig's shock f52-57. The gag is 1.9 s (was 1.3): the 1.2 line (1.42 s) is
  placed at stage 5. Don's look to camera stays only on "Customer success." (117).
- Sound for stage 7 (the review): a fwip at the throw, a click at the catch, a breath out at the relief, a cheerful
  corporate ding on the 1/5, silence at the double take, a sharp breath in at the grip.
- Stage 5: Don's arm sweeping out on the rise (f24), the phone over the robot's face (f12), the caught phone near the
  frame's left edge.

## 7c. Stage 2a: the room, the marks, the cameras (21 Dec)

`src/os32_set.py` (new file): `room()` is `pt_room.room` (Prompt Telephone's approved 9:16 view of the canon room) in
episode 11's state: the portrait healed (`fs_set.PSTATE "clean"`), First Search's calendar right of it
(`cs_cal.wall`, scaled by the portrait's ratio 0.72/1.12, at (600, 150)), Mom's chair off, the shredder on its mark.
`python3 os32_set.py OUT` writes the elevation, one still per camera with the marks, and one with the cast as flat
silhouettes (a camera check only; no hands are judged from it).

**Marks** (world units; scales are E16's until stage 3's line-up): Don (476, 500) his canon home · the robot (410,
432) a step behind him, screen left · Sofía (345, 458) zone A · Pam (694, 418) her desk · the Client in the door (86,
404), at his act-3 mark (670, 530: in front of Don, right of the shredder, nearer the camera, so 3.3 looks over his
back) and stopped by Pam (312, 492) · Pam at the door (238, 458). Walks: R1 door → mark, R3 mark → stop, R2 stop/door.

**Cameras** (three sizes: x1.62 wide, x2.5 medium, x3.5 close, plus the door at x1.8 and the desk at x3.2): WIDE,
DON, DOOR, OTS, CLIENT, AT_DOOR, PAM, DESK, SOFIA, each with the v31 shots it serves (`CAMS`).

**Signs whole or out (G3):** `os32_set.sign_faults(cam)` checks the logo, the portrait, the calendar, the cabinet,
the shredder and the CEO plate against every camera; its plant (a camera cutting the cabinet) fails. v1's first
cameras cut the portrait's plate, the calendar, the logo and the cabinet; all nine pass now.

**Seen, for stage 3:** Sofía (0.47) and Pam (0.54) read small beside Don and the Client: the line-up decides (Day
One v4: Pam = Sofía, Don ×1.10, scaled by depth). Pam's taped plan is a canon desk prop (`bp_set._desk_things`,
`fs.plan_taped`) that `pt_room` leaves off as "a later episode's": episode 11 is that episode, so it comes back in 2b.

**Props table** (CANON.md "Props": episode 10 as built → episode 11), to confirm at 2b:

| Prop | First Search v39 / v31 | v32 |
|---|---|---|
| OUR FIRST CLIENT | `fs_set.portrait`, PSTATE "clean" at the end | the same, in `pt_room`'s place (508, 128) |
| Wall calendar | `cs_cal.wall` → `fs_film30.calendar` | the same drawing, (600, 150), scale 0.643 |
| Pam's taped plan | `fs.plan_taped` (bp_set's desk prop) | on her desk until 4.1, then under her arm (`wrap_palm` row) |
| Shredder | `bp_set._shredder` | on its mark |
| Mugs | `da_cups` | Pam's mustard mug only if a shot needs it |
| Phones and their screens | `cs_props.phone`, `phone2` (inserts) | the inserts as drawn; held phones by the canon row (`phone_grip` / Gemini paints) |
| The AI site plan, the printout | `cs_props.ai_site`, `plan` | the insert as drawn (D0); the printout and its ball: prop sheet (F6) |
| The robot's cards and visor | `cs_board.robot_signs`, the visor close-ups (v26) | on the canon robot (`robot_ps`), checked at stage 3 |
| Name badges | on every rig | off (D2) |

## 7d. Stage 2a v2 (21 Dec, after the outside camera audit; Tomas: "tvarkom", then the grill)

Picks: 3.3 Don walks to the Client (over the Client's shoulder); R1–R3 in code from *Coming to the Meeting*'s walks;
singles stay full shots (the figure 78 % of the height; in 9:16 the canon's big heads already give the face ~110 px).
`src/os32_cams.py` solves the cameras from the cast at line-up size (Day One v4: Pam = Sofía, Don ×1.10, by depth; the
Client and the robot at E16's ratios; Pam behind her desk at E16's 0.62), with headroom (W/FS 11 %, M 8 %, C 5 %),
the signs, the widths, the shoulder share (OTS 20–30 %) and the backdrop tangents (a head with 5 % of the width
around it crossing an object's edge: the monitor, the ficus, the door, the glass, the counter top, the cabinet).
Twelve cameras: WIDE (kept), DON, DON_CU, ROBOT_CU, DOOR, OTS, CLIENT, CLIENT_CU, AT_DOOR, PAM, DESK, SOFIA.
Marks moved: the robot 18 left (apart from Don), Pam at her desk 36 right (clear of the monitor), Pam at the door 32
right (clear of the ficus), the Client stopped 42 right (apart from Pam). **Proposed:** act 3 (3.3–3.5b) in zone A
(Client 320, 520; Don steps to 440, 495): every place at the desk end crossed an edge, and the floor ends at 540.
**Picked 21 Dec 15:14** (Tomas: "taip, taip"): the twelve cameras and act 3 in zone A. The camera stills carry the
canon's rest hands (Tomas: "visi liko be riešų?"): Don D-stand, the Client K1, Sofía S2 (her coded ball hands off),
Pam P-D1 (the pose library's D sheet, painted on her own rig, plain short nails: `os32_pam_hands.py`, Tomas "pam irgi
turi rankas paprastas be manikiuro"), the robot its own. Close-ups end above the hands at rest (no hand cut by the edge).
Found: `client_ps` is episode 14's oily Client and `sofia_da` E16's suit: v32 draws `client_ob` (his office look)
and `sofia_cs` (her episode-11 look), as v31. Hands off in these stills (stage 3 brings the Gemini cut-outs);
badges come off at stage 3 (D2).

## 7e. Stage 2b: the prop sheets (21 Dec)

`src/os32_props.py` draws each prop with the film's own code, called (nothing in `cs_*`, `fs_*`, `pt_room` changed), in
its camera in the canon room, at full size and at 270 px:
1. **The wall calendar** at (600, 150): THU 11, the page tearing off (First Search's `fall`), FRI 12; and in WIDE.
2. **The crumpled printout (F6):** v31's `cs_v15b.ball` (straight facets to one centre: a gem in silhouette) beside
   A, blue paper (`ball_paper`: a lumpy outline, three corners poking out, soft hollows, short creases, a white
   corner) and B, the white back out with the blue print in the folds; A and B a fist's size (radius 9.5 against v31's
   7.5), beside his head in CLIENT; each also as a black silhouette.
3. **The roll** (3.1b) in the room, no longer an insert: it runs the floor from the robot's side, over the doormat, and
   knocks on the front door's glass (`ROLL_CAM` (128, 380, 3.2); also in DOOR).
4. **Bay 7 (A5):** v31's 4.2 beside the stressed slot: the rest darker, the hole darker still, a red ring round it.

**v2 (Tomas 21 Dec 15:31: "B+, kalendorių taisom ir kitame filme, A6", after an outside prop audit):**
`src/os32_printout.py` holds one look for the AI printout (ai_site's blue, the white back, its numbered square) used
by the roll (`band`, `roll_end`: a wide printed band, an open paper spiral, a contact shadow; four phases: approach,
impact with the band waving, rebound half a diameter, settle), the ball (`ball`, B+: ~65 % white back, blue in two
open folds, one numbered square, four folds that break, one short corner up) and bay 7 (`plan_a6`: no ring, the rest
muted 25 %, MY GARAGES bright, the AI sheet under hers shows only its blank edge, the hole torn by ONE outline
`tear7` with white fibres and nothing printed through it; `piece7` cuts his pocket piece by the same outline from the
same whole plan, so they fit). The calendar v2 is `src/cal_tear_v2.py` (opt-in, shared: the rings and header on the
pad, the nail on a string, a perforated top, a curling page, a moving shadow); One Star uses it (`os32_set.CAL_V2`);
First Search takes it in its next version (its render is rebuilt then; nothing of First Search is changed now).

## 8. Files

v32 lives in new files only: `src/os32_set.py` (marks, cameras, props switches), `src/os32_scenes.py` (the shots
in the room), `src/os32_film.py` (the build and the gates), `src/os32_regress.py`, and the pages named above.

**Never edited in this work:** `client_ob.py`, `of_cast.py`, `sofia_ob.py`, `cs_scene*.py`, `cs_film_v*.py`,
`cs_os*.py`, `cs_grips.py`, `kit.py`, `hands_*.py`, any `fs_*` (First Search), any canon copy pinned in
`canon.lock`, any locked `bp_set` drawing. A change one of them seems to need is reported first.

**Version budget:** stills: two tries per spot, then options (rule 10). Rough cuts: two before stop 7's fix round;
a third needs a ledger row saying why (`series/production-process.md`). After one hour or two full check runs
without the faults going down: stop and report (`CLAUDE.md` 7). One working version per round; a new number only on
his "tinka" (lesson 302).

## 9. Faults seen outside this film (reported, not fixed here)

| Date | Where | Fault |
|---|---|---|
| 21 Dec | `client_ob.client` (Noir 2 v44, 8 Dec, `LIMB44`) | Changed a shared rig that a finished film patches by its source text; One Star v31 stopped building. Any other film patching `client_ob` by source should be checked. |
| 21 Dec | v31 render | The build writes `cs_scene*_timing_v31.json` and `one_star_rough_v31_timing.json` into `src/`, untracked; not covered by `.gitignore`. |
