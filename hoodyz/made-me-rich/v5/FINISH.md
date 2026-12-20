# My AI Made Me Rich v5: working document to finish and polish

19 Dec 2026. The working list from today to release. Read with [`CONCEPT.md`](CONCEPT.md) (decisions, shot list) and [`../PROCESS.md`](../PROCESS.md) (stages 0-12).

Branch `made-me-rich-v5`, last commit `c8787875`. Nothing in this document is built yet. Each item is done only on Tomas's word.

**Working rules (Tomas):**
- A still before any render, at full size and 270 px, with the viewer's checklist.
- Before a change: "Keičiu: X. Visa kita lieka."
- A question is not a task.
- Two failed tries at one spot: stop, show options with pictures.
- Hands: the uptimez canon first, at every change.
- Elbows never broken.
- A gate fault is a stop.
- Two polish rounds per gate.
- Commit on "tinka" / "commit and push".
- No mp4 in git.
- Shared kits only through opt-in flags.
- His picks outrank any audit.

---

## 1. Where the film is

| Stage | State |
|---|---|
| 0-5 decisions, concept, shot list, cast, props, G1-G5 | done, committed |
| 6 frame 0 and the first second | done (approved 13 Dec) |
| 7 voices | done: 8 lines, `timing.py` is the one source; film 786 frames = 26.2 s |
| 8 blocking animatic | done; mute test round 2 PASS (4-5 of 5, three viewers) |
| 9 hardest-move tests | **in progress:** bill tug ✓, car interior ✓, coin pick M2 ✓, street staging 6/8/9 ✓ |
| 10 full motion and polish | not started |
| 11 sound | not started (voices only) |
| 12 QA, cover, release | not started |

**Per shot, what moves today** (`animatic.py`):

| Shot | s | In the animatic | Motion still to do |
|---|---|---|---|
| 1 | 2.0 | full motion (stage 6) | breathing, blinks, antenna (stage 10) |
| 2 | 1.5 | key held | bill into the slot, reels spin, counter $100 → $1,000,000 |
| 3 | 2.0 | key held | high five missed, laptop shut, carried, jump off the desk, walk out right; OUR→ITS pop at ~F135 |
| 4 | 1.0 | key held (named hold) | his palm settles, the face turns ecstatic → confused, gasp |
| 5 | 2.5 | key held | the passer-by's coin falls into the cup, the cat peers in |
| 6 | 2.0 | **motion ✓** | — |
| 7 | 1.0 | key held (named hold) | Eva's look Hoody → robot, the bounce settling |
| 8 | 2.5 | **motion ✓** | — |
| 9 | 1.5 | **motion ✓** | — |
| 10 | 1.5 | key held | coin into the slot, 777 (the same face as shot 2) |
| 11 | 2.5 | key held | bill burst, the swing in 3 phases, shades to Eva, the jaw drop |
| 12 | 1.0 | key held (named hold) | Eva: door → Hoody |
| 13 | 2.0 | key held | Eva crosses and sits, the $100 drifts into the cup, ITS→OUR on landing, he lights up |
| 14 | 3.2 | keys + end push | the robot's step and pinch, the two lines, the push to the seam |

Three of 14 shots are in motion (~4.8 s of 26.2 s). Most of the remaining work is stages 9-10 for the other eleven.

---

## 2. Deep audit (OK / FAIL, with evidence)

### Story and the protect list

| # | Point | Verdict | Evidence |
|---|---|---|---|
| 1 | Protect 1: OUR→ITS on the left-hanging high five | partial | label is ITS in shot 3's key from F105; the switch at the shut (~F135) and its 0.5 s pop are not animated yet |
| 2 | Protect 2: frame 0 tug | OK | stage 6 approved, `s6_strip`, G5 seam PASS |
| 3 | Protect 3: MY AI naive | OK | M2 has no thumbs-up gloat; "Reinvesting." sincere; audit "greed" motive rejected (16-17 Dec) |
| 4 | Protect 4: last coin → slot match cut | partial | the coin stays in frame at the end of shot 9 (110 px pull-away); shot 10 is a held key. Not measured as a match cut yet (position/size across 479→480) |
| 5 | Protect 5: the loop | OK as keys | G5: claw 0.7 px, bill 0.9 px. Shot 14's motion is not built, so the seam must be re-run after it |
| 6 | First joke by 0:01, physical | OK | the yank and the bill sliding out by F28 |
| 7 | Every turn a physical action | partial | the action exists in keys (shots 3, 8, 11, 13); only 8 moves. The mute test passed on keys, so motion must not blur them |

### Staging and continuity

| # | Point | Verdict | Evidence |
|---|---|---|---|
| 8 | Hoody never passes through the car | OK | shot 6 walk-off behind the tail, shot 8 walk-in from the left (Tomas "1") |
| 9 | Shot 6 F33-59: the door hides him to the chest | accepted | Tomas picked "1". Keep it out of new audits |
| 10 | Shot 7 follows the car's new stop | OK | camera (2.4, 800, 1060), Eva (695, 1044). Key held, so Eva's look is not animated yet |
| 11 | 8→9 cut | OK | shot 9 starts on M2's last pose; continuity gate: no snap (max 14.80 vs 14.59 neighbours) |
| 12 | Shot 9 pull-away only 110 px | limit, told | the camera cannot follow past the set's edge. The car "leaving" reads small. Section 4, decision D3 |
| 13 | Shot 9 robot's other hand stays on the door | OK (M2 pick) | — |
| 14 | "Seriously?" hand ~40 px from the left frame edge (shot 8 at 1.15) | WARN | not text, so the safe-zone gate passes. The composition rule says nothing cut at the edge; it is not cut, but tight at 270 px. Check on the still |
| 15 | Shot 11 → 13: the car parked at the casino | to check | the prop timeline says parked 11-13; shot 9 now ends at +140+110. Compare the parked car's x in 11/13 with shot 9's last x on one sheet |
| 16 | Shot 5 cup size (round-2 note "cup too small") | open | `props.CUP_P4` (10 % wider, darker inside) is a car-staging flag; shot 5's cup is not checked against it. The cup must be one size in 5, 8, 13 and 14 (prop timeline) |
| 17 | Shot 13 label | partial | the key shows OUR MONEY from F630; the shot list says ITS until the bill lands. A cause per switch, never a flash, so it must switch on the landing frame |

### Hands and arms (canon first: `rules-hands-and-phones.md` §0, the lessons on elbows/thumbs)

| # | Point | Verdict | Evidence |
|---|---|---|---|
| 18 | arm_gate | OK | 0 of 16 shots fail (19 Dec) |
| 19 | Shot 8 cup held from its side | OK | elbow 107°, fist over the lower front (Tomas "tinka") |
| 20 | The free hand: one thumb, on top | OK | fixed 15 Dec |
| 21 | Gate passes are not proof | rule | the cup fold (~45°) passed the reach-ratio gate. **The gate measures distance, not the inner angle of a held-prop arm.** Add `HOLD` angle 74-145° for every cup/shades/glass arm before stage 10 (D5) |
| 22 | Arms not yet drawn in motion | risk | shot 3 (laptop under the arm, at 0.6 reach), shot 11 (swing R3-A), shot 13 (Eva sits with phone + shades), shot 14 (pinch from the cup). Each gets a strip at 10 fps |

### Timing, sound, QA

| # | Point | Verdict | Evidence |
|---|---|---|---|
| 23 | No shot under 0.8 s | OK | shortest 1.0 s (4, 7, 12) |
| 24 | Lines inside their shots | OK | `timing.py` flags none |
| 25 | Music, effects | not started | v4 cue sheet to re-time to `timing.py`; 120 BPM grid (15 frames per beat) |
| 26 | `qa.py` with `lines.json` | not run | stage 12 |
| 27 | Motion gate on the animatic | not run since stage 9 | named holds: 4, 7, 12, 14 deadpan. Shots 2, 3, 5, 10, 11, 13 are frozen keys, so they fail until stage 10 |

### Documents and repo

| # | Point | Verdict | Evidence |
|---|---|---|---|
| 28 | **mp4 files in git** | **FAIL** | 4 tracked test clips despite `.gitignore` `*.mp4` (they had to be forced in): `stage8/mmr5_animatic_540.mp4` (246c434d), `stage9/mmr5_s9_shots6-8-9_540.mp4` (246c434d), `stage9/mmr5_s9_coin_M2d_540.mp4` (6cc62fb6), `stage9/mmr5_s9_tug_540.mp4` (49bab315). Fix: `git rm --cached` them, files kept on disk (D1) |
| 29 | Untracked scratch PNGs | partial | about 30 in `g5/` and `hands_round/` (`el_now_*`, `el_out_*`, `cup_s*`, `car_6_*`). Keep the ones that document a decision, delete the rest from disk (D1) |
| 30 | CONCEPT.md stale lines | FAIL | "Total: 720 frames, 24.0 s" (it is 786 / 26.2 s); the format line "about 24 s (720 frames)"; shot 14's lines sit in the reaction column, not "Line"; §10 "Left open" still lists the women (done) and the pronoun-line cost (settled in stage 7); §11 "Next steps (13 Dec)" is long past |
| 31 | PROCESS stage 9 list | FAIL | it still names "the shades lowered" and "the cup turned over and shaken". Neither is in the v5 shot list (the deadpan cup was v4's ending; v5 ends on the loop). The real hardest moves left are in §3.1 below |
| 32 | g4 key names | to check | shot 3 key is called "(greedy)", 11 "(resent)", 14 "(bitter)": these must be Hoody's faces, never MY AI's (protect 3). Shot 14 in CONCEPT says Hoody `deflated`: one name for one face |

### What correlates

1. **Keys pass, motion is untested.** Rows 1, 4, 5, 7, 17, 22 and 27 have one cause: eleven shots are held keys. The mute test read the keys, so stage 10 must keep each key's action as clear as the still (the action on its frame, the reaction after it).
2. **Gates that measure the wrong quantity.** Row 21 here, and lessons 249-254 (hand gates that counted names). The cup fold passed. Every held-prop arm needs an angle gate, not only a reach gate.
3. **Car staging moved, its neighbours did not.** Rows 12, 15 and 16: the car, cup and Hoody moved for shots 6-9 (ACT_DX, HX9, CUP_P4), while shots 5, 11, 13 and 14 still use the earlier marks. One prop timeline, measured per frame, closes it.
4. **Docs lag the work.** Rows 28-31: commits were made per test, the doc's summary lines were not.

---

## 3. The plan to finish

### 3.1 Stage 9, the hardest-move tests left (540 px clip each, 4 phases, staggered starts, approved one by one)

In story order. Each starts with a key-strip PNG; the render follows only after "tinka".

| # | Shot | Move | Risk to test | Canon / lessons |
|---|---|---|---|---|
| T6 | 3 | the high five missed, the laptop shut and tucked, the jump off the desk, the walk out right; the OUR→ITS pop | the robot carrying the laptop at 0.6 reach; the hop with fixed bones; the pop as a cause (the shut) | rules-hands "a hand that changes job"; small cast reaches less; label pop 0.5 s |
| T7 | 11 | the swing: the women lift MY AI in 3 phases (elbows 155/142/133), the bills burst, the shades pass to Eva | three people's hands held; fist over its hand within 9 px; the shades' pinch | HAND_JOBS film row R3-A; `pinch` v9.1 for the shades |
| T8 | 13 | Eva crosses and sits; the $100 drifts from the casino door into the cup; ITS→OUR on landing | sitting on steps (rules-legs); the bill's path readable at 270 px; a label switch on one cause | rules-legs; prop timeline |
| T9 | 14 | the robot on the step pinches the $100 from the cup; the two lines; the push into the seam | the claw onto the bill's corner at 130°; G5 re-run on the moving frames | G5; seam point (540, 1098) |
| T10 | 2 + 10 | slot reels and counter; the coin into the slot (match cut from shot 9) | one slot face for both; match cut measured | lesson on match cuts (v4 coin F461→462) |

Lighter moves (shots 4, 5, 7, 12) go straight to stage 10: one take each, no clip of their own.

### 3.2 Stage 10, full motion and polish

1. Put T6-T10 and the light moves on their frames in `animatic.py` (MOTION dict).
2. Every hold breathes and blinks. MY AI's antenna sways, and glows while it talks.
3. Secondary motion: the cat in 5, 11, 13 and 14 (turns its head, its tail); Eva's phone in the car.
4. Gates on every frame:
   - continuity;
   - motion (the named holds only);
   - arm_gate with the new HOLD angle;
   - safe zones;
   - G5;
   - the prop timeline measured per frame (cup, coin, car, shades, bills).
5. Show changed frames as stills, not a render per fix.
6. **Polish: two rounds, then stop.**
7. A cold mute test on the motion cut (3 viewers). Add the questions on "where did the robot's money come from" and "whose coin is it in shot 10".

### 3.3 Stage 11, sound

1. Re-time v4's cue sheet to `timing.py`: the pig clink, the reels, the engine, the coin tick, the casino burst. Each cue on a frame.
2. Music on the 120 BPM grid. Same money sound and 777 motif in shots 2 and 10, no cartoon boings.
3. Voices dry. MY AI's locked voice keeps its one effect.
4. Takes are never spliced or cut, only end silence trimmed.
5. `qa.py` with `lines.json` after every mix change. Sweep each line ±0.1 s and ±1 dB, and lock the middle of the passing range.

### 3.4 Stage 12, QA and release

1. `qa.py` GATE PASS: 1080×1920, 30 fps, BT.709, −14 to −16 LUFS, ≤ −1 dBTP, all 8 lines recognised. Also the safe-zone, continuity and loop gates.
2. Timing trims if needed: holds only, never cutting work already made.
3. An outside audit: triage table, protect list, two rounds at most.
4. Tomas watches with sound. Then:
   - README and CONCEPT updated;
   - commit (code, not renders);
   - `/cover`, then `POST.md`;
   - merge on his word.

---

## 4. Decisions (Tomas, 19 Dec)

| # | Decision | Pick | What it changes |
|---|---|---|---|
| D1 | Repo clean-up | **A** | 4 mp4 untracked (`git rm --cached`, kept on disk); 74 unreferenced scratch PNGs deleted |
| D2 | PROCESS stage 9 list | **A** | T6-T10 replace "shades lowered" and "cup turned over" |
| D3 | Shot 9's 110 px pull-away | **A, accepted** | no set change |
| D4 | Test order | **B, riskiest first** | T7 swing → T9 seam → T6 high five → T8 Eva sits → T10 slot |
| D5 | Hold-angle gate | **A** | `arm_gate.py` gets HOLD 74-145° for every arm holding a prop, before stage 10 |
| D5 result | Gate on motion frames (19 Dec) | **A, then A** | `arm_gate.py` now gates every frame of shots 6, 8 and 9 (it only saw G4 keys before, the cup fold's cause). A hanging arm at rest (wrist < elbow < shoulder, nothing held, ≥ 150°) is a rest pose. The low-elbow exception for shots 8-9 reads "elbow below the shoulder, not over the torso". Two in-between frames (8 F51, 9 F6) bend to 143° via `hoody_arm_keys.no_gap` (keys unchanged). **0 of 196 fail** |
| D6a | Eva and the shades on the steps | **she puts them on** | shots 13-14 redrawn: shades on Eva's face (prop timeline); tested in T8; frame 0 is unaffected (Eva is not in it) |
| D6b | The loop's wrist sign | **gold bracelet stays** | — |
| D6c | The cash stack in the car | **Y + polish (19-20 Dec)** | After A (lift) failed on reach (wheel 35 px, door 125 px, M2 re-solve): no lift; under-seat 3 layers with the cash drawn under the cushion (`g3.THRONE`); the side stack 12 layers, 10 % wider, 2 layers sunk behind the door, bundles turned, a big $ on top, two more notes out, the band 15 % narrower (`props.cash_stack(mess=2)`, `g3.SIDE_POL=2`); MY AI's free hand on its top corner; Eva's phone lower, her hand half behind the cash (`P4_PHONE (.4, 1.0), .74`, H2); the door hand solved each frame (`R_door`, byte-identical at the old height). Audit triage 20 Dec: the 'offer the coin' beat and a bigger coin rejected (story, match cut), the chest disc is the shared rig |
| D6d | Shot 7 and shot 8's end camera (20 Dec) | **7: (2.2, 790, 1080); 8 end: (1.10, 555, 1140)** | 7: Eva, phone and MY AI all in frame (2.4 cut her phone). 8: CASINO clears the title bar; 1.15 sat on the set's floor clamp, so a lower y never moved it |
| T7 | Shot 11, the swing (20 Dec, in test) | **B+ with a camera that follows the bill** | MY AI held up between the women, no vertical swing (it rose 4 px inside the canon corridor), it kicks its legs for joy; phase-3 arms 132 -> 116 deg (the fists off its head); the women's elbow sides held (no flip); the camera wide (burst, lift) -> in on the door 2.0 -> follows bill2 across the street -> Hoody CU 1.75; bill2 comes at the lens growing, the tease F55-60 by his face, a gust out left; Hoody resent -> aghast -> hope -> late take -> deadpan. `stage9/swing_t7.py`, arm gate covers its 75 frames. Ending A; no cat gag (not picked) |
| T10 | Shots 2 and 10, the slot (20 Dec; audit 7.5, Tomas: "only what correlates") | **in the animatic** | One face (SC.slot_face), one spin (P.reel_blur, opt-in). Shot 2: the claw pushes the $100 in (F0-9) and pulls out, the reels spin from F7 and stop on 7 at F16/20/24 (a 2-frame drop), the counter runs $100 -> $1,000,000 (F24-33), the gold frame F30. Shot 10: the match cut from shot 9 measured (the coin at (995, 1233), r 46, moving 6 px/frame), it arcs to the mouth and sinks (F0-13), spin from F12, stops F20/24/28, silence on $0 F29-32, $1,000,000 at once F33 with the gold frame and JACKPOT lit, the bulbs one by one F36-44. The correlated look (SC.CASINO_LOOK): back machines and carpet dimmed, no dark panel behind the coin, no coin icon, SPIN less glossy, JACKPOT dim until the win. Not done (not correlated): the pincer opening in 9, the coin edge-on, SPIN flash, the label pulse. `stage9/slot_t10.py`; arm gate 0/577 |
| T8 | Shot 13 (20 Dec: A elbow-out and B elbow-in both failed, two tries, options; Tomas D) | **in the animatic** | Eva wears the shades from F0 (put on across the cut, D6a; `g2.EVA_SHADES_ON`, also shot 14), chin up F9-14 (`head_tilt`), a white glint across the lenses F15-19, the same smug smile; the $100 out of the casino door, over the road, nose-down from above into the cup on F26 (it read as going into his sleeve), ITS -> OUR on the landing (0.3 s earlier than the old key); Hoody's eyes on the bill, realise F27-32, the grin from F33. Arm gate: the shades are worn, not held, in 13-14. `stage9/shades_t8.py`; arm gate 0/487 |
| T6 | Shot 3, the missed high five (20 Dec: A, audit 7.4 "tvarkom", UNPAID not enlarged) | **in the animatic** | Staging A: MY AI on the desk corner beside the open laptop (pick 17), its hand rises to his palm and passes it (F0-12), the lid shut slow then the snap (F20-30, OUR -> ITS on the shut), the hand stays on it (F30-37), the laptop lifted by its lower edge into a tuck at its left side, upright, lid back to camera, the mitt on its front (F37-43), crouch, the jump onto the sofa's seat (13 Dec key B as the landing), the squash, out right; its shadow shrinks in the air. Hoody leaps onto his toes (34 px, `hoody_dy`), the late take: dollar eyes to the snap, the smile outlives them (hopeful F30), realise F33, doubt F36 with his eyes down-right, then after the laptop (`hoody_gaze`; both opt-in, 0 = as before). The pig is hidden F0-40 (A, picked). `stage9/highfive_t6.py`; arm gate 0/427 |
| T9 | Shot 14, the seam (20 Dec, "proceed") | **in the animatic** | MY AI in from the right on the street, three hops up the steps (it floated over the road at step height first), the arm up by IK, the pincer open over the corner, down and shut by F50; from F50 the approved key itself (G5 PASS); Hoody's bubble F6 until MY AI's (F66), none in the push; the camera eases onto the seam F86-95 (it was a cut). `stage9/seam_t9.py`; arm gate 0/367 |
| Bill v2 | The $100 note everywhere (20 Dec, "tinka") | **v2** | `props.BILL_V2`: a bold $, 2.35:1, square corners, crease, lifted corner; three paper states (flat, C, S) for bill2 (`props.bill_bent`); sheet `props/bill_v2_sheet.png`. G5 still PASS (claw 0.0 px, bill 1.6 px) |

Still open: the swing as an uptimez canon row; the YouTube title.

## 4b. Order of work from here

1. ~~D5: the HOLD gate~~ done, 0 of 196.
2. ~~D6c~~ done (Y + polish, 20 Dec).
3. T7, then T9, T6, T8 (with D6a), T10. Each test starts as a key strip PNG and is rendered only after "tinka".
4. Stage 10, then 11, then 12, as in section 3.

## 5. Doc fixes to make together with the next commit

- CONCEPT.md: total 786 frames / 26.2 s (format line and under the shot list). Move shot 14's lines into the Line column. §10 and §11 rewritten as pointers to this file.
- PROCESS.md stage 9: the move list per D2.
- HAND_JOBS.md: shot 8 rows (the cup from its side, the free hand's keys; no thumbs-up), shot 6-9 Eva and car rows as built.
- This file: tick items as they close; it is the one open list.

## Sound notes for stage 11 (T6 audit, 20 Dec)

- Shot 3: a tiny cash-register ding on the dollar eyes, a dry CLACK on the shut (F30), the music drops out for the take, a small click on the pickup, a cheerful two-note on the way out.

## Stage 10 log

| Step | Date | What | Gates |
|---|---|---|---|
| Talk glow | 20 Dec | MY AI's antenna glows and its visor squashes with its own voice, per frame from the line's loudness (`animatic._talk_track`; `myai.TALK`, opt-in in the shared rig, 0 = as before): shot 1 F40 "Trust me.", shot 8 F395 "Reinvesting.", shot 14 F756 "You said...". In shot 1 the "Trust me." bubble covers the antenna, so only the visor shows it (open). | animatic gate, G5 |

| Alive | 20 Dec | The held shots 4, 5, 7, 12 drawn per frame with a breathing camera (+-0.4 % over 2 s); everyone blinks and Hoody's hair bobs on the film's clock (`kit.FRAME`, `eva_head` reads it), MY AI's antenna sways (`myai.SWAY`, 17 cycles a loop), the cat's tail wags (`CATFX['wag']`, 30 a loop); all opt-in in the shared rigs. `BLINK_OFF = 760`: blinks in 5 (F212), 7 (F350), 12 (F605), 14 (F710), none on the seam frames; none found for Hoody in 4. | animatic gate, G5, continuity (no spike in 4, 5, 7, 12) |

Open for stage 11 (sound): `h_oh_hope` starts at F668, but since T8 the bill lands on F656 and the grin is F663: move it to ~F660-663.
