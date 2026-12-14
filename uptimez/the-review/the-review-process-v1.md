# Approved. (E16): working process v1 (14 Dec)

This file governs **this chat's** work on E16 *Approved.* from today until the master. It replaces the status and order parts of `the-review-plan-v1.md` (that file stays as the record of 28–30 Nov, unchanged). Source of the findings: the audit of 14 Dec on `main` a497fc0 (board v2 rebuilt: 62 frames, all frame checks ok; scene checks lines/loop/tape/props PASS).

Ledger: [`the-review-ledger.md`](the-review-ledger.md). Every version of anything gets a row there **before** it is built.

---

## 0. Standing rules (Tomas's, apply to every step)

1. **A question is not a task.** Answer it (cause first), touch nothing.
2. **Do only what was named.** Before any change, one line: `Keičiu: X. Visa kita lieka.` Report other faults, don't fix them.
3. **Canon first, every time**, in this order: STORYLINE → `DITreneris/uptimez` CANON.md → set page → props table → hands page (`docs/rules-hands-and-phones.md` in uptimez, wins over the copy) → E15 *as built* (15a/15b final frames) → `docs/lessons.md` for the topic, listed with numbers in the reply.
4. **Never invent** a prop, room, size, hold or gesture. A new prop or a known prop in a new state gets a prop sheet and his approval first.
5. **Hands:** rig hands only, one per wrist, never drawn over a rig's hand; no broken elbow, ever; thumb up with elbow down and hand raised. Hand-jobs table read before every hand change.
6. **A gate fault is a stop.** Never send a still or board that fails any gate (hands, speech, props, set, grounding). Gate counts are not proof that a frame is good.
7. **Stills (.png) before video.** Look at each still as a viewer at full size and 270 px, with the checklist (every character: head, two arms, two hands; nothing cut at the edge; nothing over a face). Send and wait: commit only after "tinka".
8. **No render after each small fix.** Batch the fixes; render (segment first) when the list is closed or he asks.
9. **Two failed tries at one spot: stop.** Give options with pictures; no third try on my own.
10. **Fix the essence before polish.** Don't change design or staging nobody asked for.
11. **Jokes read in the picture.** No gag built on sound; sound only supports. Voices dry; effect only on the robot.
12. **Bubbles** only through the series bubble canon (`speech.draw`, `rules-bubbles.md`, `series_look()`); never switch a line between bubble and named card without asking.
13. **Vertical frame:** characters big, out of the bottom dead zone; any narration at the top.
14. **This film only.** Don't grow the work into other films or series migrations. E15/15b is a dependency, not this chat's work.
15. **Branch:** `uptimez-the-review` (recreate from `main`). Push only when he says.

## 1. What changes against plan v1 (decision D0, his pick)

E16 was set to finish under process v1 (29 Nov). The audit shows v1's prose budgets did not hold (K1 v8 / K2 v6 on a budget of 3; script v5 on 4; five concept reviews). Proposed for E16 from today, taken from process v2:

| Add | Why |
|---|---|
| **Ledger** that blocks a build over budget until its row says why | nothing counted versions in Nov |
| **Talking board** stop (people, sound on) before any new drawing | E15 v21 failed with people on 8 Dec after weeks of animation; E16 has never been watched with sound |
| **Deferred-reads register** (§4) | five reads "to the animatic", four fixes "not re-tested" |
| **3 cold viewers, not 2**; a fix counts only after a retest | "1/2" appears 42 times in plan v1 |
| **Segment renders** before full renders | render time |

**D0 options:** A) adopt all five (recommended) · B) ledger + talking board only · C) stay on v1.

## 2. Phases and stops

| # | Phase | Output | Pass | Budget | Stop |
|---|---|---|---|---|---|
| **P0** | Restart | branch from `main`; ledger with backfilled rows; this file; `INDEX.md` row 16 corrected (not "concept stage") | builds rebuild: `rv_scenes.py check` 4/4, board frames 0 faults | — | — |
| **P1** | Paper pass (no drawing) | `the-review-chain-v1.md`: (a) one-page "therefore / but" chain; (b) gag map with every gap > 6 s between physical jokes and > 8 s between lines marked; (c) E15-as-built prop check (throne tags, REVIEW card, $49,999, PAM on the mug, tape, Sofía, robot's voice role); (d) trim proposal with seconds per act | every beat linked by *therefore/but*; every mismatch with 15a/15b listed with frame file | 2 | **S1** |
| **P2** | Talking board | `rv_talkboard_v1.mp4` (540): board v2 frames (fixed per S1, no new drawings) cut to the 11 takes, bubbles in the series look, only joke-carrying effects; a one-question sheet ("What is funny at the end?") + the direct questions from §4 | speech_gate 0; G3; 3 cold agents on frames for reading; **then 2–3 real people with sound** (he runs it) | 2 | **S2** |
| **P3** | Story lock | script v6 generated from `rv_scenes.py` with the picked trims/lines; board v3 only for changed shots | P2 answers recorded per §4 row; length decided | 2 | **S3** |
| **P4** | Canon migration (needs D2) | `rv_hands` routed through `canon_hands.setup(edition=…)`; open holds redrawn on existing rows (`sheet_hold`, film-size `handle_grip`); hand-jobs table v2 | hands gate 0 + independent hand audit (fresh agent) + stills per shot to "tinka" | 3 per shot | per still |
| **P5** | Animation, by risk | segment renders in this order: (1) 0:00–0:04 seam and fall (M1), (2) 6.1–6.10 the silence (M4/M5), (3) 3.3–3.8 machine and catch (M2), (4) the rest | all gates on every drawing; before/after strips; 10 fps strip on every hand action | 3 per segment | per segment |
| **P6** | Rough cut | full film 540 with sound | G5; 3 cold viewers, words on; same people as P2 if possible | — | **S4** |
| **P7** | Polish | numbered fix lists, segment renders | each fix seen in the render | 5 | — |
| **P8** | Master, cover, close | 1080 master, cover (`/cover`), film doc as built, lessons, INDEX/STORYLINE row 16, CANON rows for new props, tag `uptimez-approved-16` | G5 on final AAC; clean-checkout rebuild; cover at 120 px | — | **S5** |

**Blocker:** P5 starts only after E15 (15b) is mastered; P1–P4 run now. P1(c) is redone when 15b masters.

## 3. What every stop sends

1. The file and one line on what changed.
2. Gates with evidence, and what was **not** checked.
3. Ledger rows since the last stop, with budget counts.
4. Open decisions as multiple choice, recommended first.
5. Risks seen on rereading.

## 4. Deferred-reads register (each row closes at P2 or is cut/escalated)

| # | Beat | Open since | Pass question at P2 | If it fails twice |
|---|---|---|---|---|
| R1 | Why Don holds back (6.4–6.7), protect-list 1 | Act VI round 2 | "Why doesn't Don press it?" → *to keep his chair* | options to him (new staging / line) |
| R2 | Don's face on APPROVER: CEO at 270 | Act VI | "Whose face is on the screen?" | larger insert / hold |
| R3 | The robot's pull causes the fall (1.1) | board v2 0/3 | "Why is Don on the floor?" | options |
| R4 | Father's approval of the Client (4.2) reads contempt | Act IV, 3 rounds | "What does Father think of the Client?" | sandbox face (eyes open, nod) |
| R5 | Don looks at his own hands (4.3) | Act IV | "What does Don realise?" | insert or cut |
| R6 | The Client's catch is skill, not luck (3.6–3.7) | Act III | "Why does the Client drop before the steam?" | accept the reading |
| R7 | The washer reads as a washer (1.5) | Act I, 3 rounds | "What does the Client fix?" | accept/cut |
| R8 | Father's palm at 2.3 = "not now" | Act II | "What does Father do to the robot?" | — |
| R9 | 5.9 "There it is." realisation has no face | Act V | "What does Father notice?" | sandbox face |
| R10 | The loop: the card under the caster was TOMORROW | Act VII | "What changed between the start and the end?" | — |
| R11 | Silent stretches 9.9 / 9.9 / 10.0 s and 20.5 s at the end | audit 14 Dec | "Where did it get slow?" | trim (P3) |

## 5. Decisions (S0, answered 14 Dec: "all a")

**D0 = A, D1 = A, D2 = A, D3 = A.** Process v2 additions apply to E16; length target ~50 s; current hands edition at P4; the robot says only "Yes.".

Original options:

- **D0** process for E16: A / B / C (see §1).
- **D1** length target before P2: A) ~50 s, trim by the gag map (recommended) · B) keep ~74 s, judge at P2 · C) split like E15.
- **D2** hands edition: A) move E16 to the current canon edition (2026-12-13) now, as a new film (recommended: it has no approved animation yet) · B) pin today's wiring and migrate only failing shots.
- **D3** the robot's voice: A) keep "Yes." only (screens speak) · B) one Don × robot exchange in a silent stretch, as in 15a/15b, wording from three options.

## 6. Done means

A master that passes every gate, read correctly by 3 cold viewers on R1–R3 (protect list), judged funny at the end by the P2/P6 people, with the ledger showing every over-budget version's reason, and nothing approved broken on the way.

## 7. Status and the revised order (14 Dec, after two outside audits)

| Phase | State |
|---|---|
| P0 Restart | **Done.** Branch `uptimez-the-review` (local), ledger, INDEX row 16 |
| P1 Paper pass | **Done.** `the-review-chain-v1.md`; S1: D4–D7 = A |
| P3a Script v6 | **Done.** `src/rv_scenes6.py` → `the-review-script-v6.md`, `rv_timing_v2.json` (47 shots, 61.8 s, 8 lines) |
| P2a Board v3 | **Done, not approved.** `src/rv_board3.py`: REVIEW at the crown, name badges off, `canon_hands.setup()`, papers by `sheet_hold`, the lying Client by the rig's own arm (`src/rv_client_flat.py`) |
| Outside audit 1 (visual) | **FAIL 3/10** (hands, holds, body physics). Triage: right on hands and holds. `saucer_hold` and card-nudge canon rows **withdrawn** (animator lock back on uptimez ca166db; the uptimez branch `rows-saucer-hold-card-nudge` stays local). Tomas: "darom kombinacija": talking board first, then B (construction sheets to 8/10) or C (simplify) **only for the shots that survive** |
| P2b Talking board v1 | **Done.** `src/rv_talkboard.py` → `rv_talkboard_v1.mp4` (sketch, "hands not final"), `the-review-talkboard-questions-v1.md` |
| Outside audit 2 (comedy, on the talking board) | 5.5/10, concept 9/10. Triage: the reviewer read Father as "Mom" (as two cold viewers did on 28 Nov) and read the climax as "the CEO approves his own review", not "Don withholds approval to keep the chair"; too few words, too much silence. Tomas: **variant A** (keep the premise, fix what reads) |

### v2 dialogue (Tomas, /grill-me, 14 Dec)

| Decision | Pick | What it changes |
|---|---|---|
| Opening (1.4) | A | DON (on the floor, cup still up): "Good evening, Dad." (14 Dec: "Dad. Good evening." heard "That good evening" 0/3 in five givings; Tomas "you choose") / FATHER: "Review." / DON: "...Tomorrow?" / FATHER: "Yesterday too." and flips the ticket to TODAY |
| Father's lines | A | Three: "Review.", "Yesterday too.", "Good hands." "Executive." is cut; the cheap chair stays as picture |
| Don, Act V | A | After SALARY $0: "Excellent margins."; 5.10 with the recline: "Executive infrastructure." (replaces "It reclines.") |
| Climax | A | After the 2 s silence DON (fearful): "...Tomorrow?" Father says nothing, flips the ticket to TOMORROW himself and leaves (the opening's "Tomorrow?" is the punchline) |
| "Good hands." | A | DON (thinks it is about him): "Thank you, Dad." Father does not look at him; Don looks at his own hands |
| Dad bigger | A | No name card. The rig stays canon (no rescale, GP 6, lesson 604); bigger IN FRAME: the entrance from a low angle at Don's place, closer shots when he speaks, the largest figure in frame |

14 lines (Don 8, Father 3, Pam 1, the robot "Yes.", the panel). Closed and kept: the robot says only "Yes." (D3), Mom is not in the episode, every joke reads in the picture, Pam's line.
Left open on purpose: Don's faces (fewer open-mouth "panic", deadpan) on the v7 stills; sound (dry, restrained) at the rough cut; length (42–50 s) after talking board v2.

### The order from here

| # | Step | Out | Stop |
|---|---|---|---|
| 1 | **Script v7** | `src/rv_scenes7.py` (delta on v6) → `the-review-script-v7.md`, new shots and lines, timing | Tomas reads it |
| 2 | **Takes** | the 7 new lines (Don 5, Father 2), 3 variants each, dry, Whisper-checked; Tomas picks by ear | picks |
| 3 | **Father's shots, stills** | 1.4 entrance (low angle), 1.6, 4.2, 5.x closer; Don's faces reviewed | Tomas "tinka" per still |
| 4 | **Talking board v2** | the v1 cut with the new lines and stills; the people test (questions sheet v2, plus "who is the old man?") | **S2**: people, sound on |
| 5 | **Survivors only: B or C** | per surviving hand shot: construction sheet → silhouettes → colour pose sheet → contact close-ups → 6-frame motion (audit 1's sequence, 8/10), or a simpler staging | Tomas per sheet |
| 6 | Animation, rough cut, polish, master | as §2 P5–P8 | S4, S5 |

Blocker unchanged: animation waits for E15b's master.
