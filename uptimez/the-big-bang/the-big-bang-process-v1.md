# The Big Bang (E17): working process v1.3 (16 Dec; v1.1 19 Dec; v1.2 20 Dec: §7, board v4; v1.3 20 Dec: §8, P7b motion)

This file governs the work on E17 *The Big Bang* from today until the master. It is written on the
series process ([`../series/production-process-v2.md`](../series/production-process-v2.md)) and on E16's
working process ([`../the-review/the-review-process-v1.md`](../the-review/the-review-process-v1.md)), which
it copies where nothing differs. Source of the findings: the process audit of 16 Dec (ledger row "process
audit"): E17 had no process file, its ledger was nine rows behind, its plates and Gemini kit lived only in
the workspace, and set work had run ahead of the script.

Ledger: [`the-big-bang-ledger.md`](the-big-bang-ledger.md). Every version of anything gets a row there
**before** it is built. The text of record is [concept v5](the-big-bang-concept-v5.md).

---

## 0. Standing rules (Tomas's, apply to every step)

E16's fifteen, with this film's names; 16 and 17 are new from the 16 Dec audit.

1. **A question is not a task.** Answer it (cause first), touch nothing.
2. **Do only what was named.** Before any change, one line: `Keičiu: X. Visa kita lieka.` Report other faults, don't fix them.
3. **Canon first, every time**, in this order: STORYLINE → `DITreneris/uptimez` CANON.md → the set page (the Blueprint; the terrace) → the props table → the hands page (`docs/rules-hands-and-phones.md` in uptimez, wins over the copy) → **E16 *as built*** (its master's last frames) → `docs/lessons.md` for the topic, listed with numbers in the reply.
4. **Never invent** a prop, room, size, hold or gesture. A new prop or a known prop in a new state gets a prop sheet and his approval first.
5. **Hands:** rig hands only, one per wrist, never drawn over a rig's hand; no broken elbow, ever. Hand-jobs table read before every hand change. A new pose is a Gemini paint on that shot's work frame, cut out with the prop it touches (concept v4 §2).
6. **A gate fault is a stop.** Never send a still or board that fails any gate. Gate counts are not proof that a frame is good.
7. **Stills (.png) before video.** Look at each still at full size and 270 px with the checklist (every character: head, two arms, two hands; nothing cut at the edge; nothing over a face). **Send and wait: commit only after "tinka".**
8. **No render after each small fix.** Batch the fixes; render (segment first) when the list is closed or he asks.
9. **Two failed tries at one spot: stop.** Give options with pictures; no third try on my own.
10. **Fix the essence before polish.** Don't change design or staging nobody asked for.
11. **Jokes read in the picture.** No gag built on sound; sound only supports. Voices dry; effect only on the robot.
12. **Bubbles** only through the series bubble canon (`speech.draw`, `rules-bubbles.md`, `series_look()`).
13. **Vertical frame:** characters big, out of the bottom dead zone; narration at the top.
14. **This film only.** E16 is a dependency, not this film's work; season 2 is read, never edited from here.
15. **Branch:** `uptimez-the-big-bang-<step>` from `main`. **Push only when he says.**
16. **Everything made for the film lives in the repo** the day it is made: his Gemini sources beside the work frame they were painted on (`gemini/`, as the prequel's), cameras in `src/` and `cameras/`. The workspace is not storage. *(New, 16 Dec: his 28 Gemini pictures, our 26 plates, stills and camera sheets, and the camera plan's code were found only in the workspace.)*
17. **A change of story is a concept version**, whatever file it lands in. An appendix is counted. *(New, 16 Dec: §8 and §9 changed the opening and the ending as appendices to v4 and were not counted.)*

## 0a. Review of 16–17 Dec and the v1.1 rules (19 Dec, Tomas: "impliment")

**What worked:** the scene file as the one source with checks that fail (they caught three line overlaps, a seam and an
action fault; v1–v3 rebuild byte-identical); cold-agent paper tests gave evidence, not opinion ("Watch me, Dad." 0/3 →
9/9; the chair cut the first laugh for 15/15; "I've finished." marked 11/12; the kill line isolated with V1′); the voices
from E16's tools, E16's robot take reused; the smoke solved from Tomas's Gemini frames after two failed drawings.

**What did not:**
1. **The order ran backwards again.** Establishing, smoke and terrace work ran before the script although P5 was frozen
   until the board; part of it was cut afterwards (1.4, 1.5; the push smoke became a wide shot).
2. **Budgets spent before the film was seen:** concept 10 of 3, script 4 of 4. Closed decisions were reopened (D18 twice,
   the cup).
3. **Claude's recommendations were wrong several times:** "He's finished." for a season-2 constraint Claude invented;
   the cup because a rule asked for a joke, not because it was funny; the socket "on Don's side" and the robot "at Don's
   shoulder" written without checking the set; the script's camera T, which cannot see Don's mark. **Common cause: the
   script was written before the staging; its words named places and cameras the set does not have.**
4. **Funny was tested late, and on paper.** G0 passed with a cup nobody laughed at: the checks measure compliance.
5. **Four outside reviews, each a round of rework;** their proposals were mixed into "our plan" in the replies and
   confused the picks (two different cups).
6. **Replies too long, too many terms.**

**v1.1 rules** (they extend §0):

18. **No asset before the board.** No set, prop, Gemini or render work for a shot until the talking board (P4) has
    shown the shot works. Claude stops itself; Tomas stops Claude.
19. **A gag is in when someone laughs**, not when a rule is met: Tomas's word, or people / cold viewers naming it. G0
    asks for that, not for any physical action at 0:01.
20. **The script names only the set's cameras and marks** (`src/bb_shots.py`). From P4 the scene file reads them from
    there and its check fails on any other name.
21. **One outside review per stage.** Its proposals are written as "the review proposes", never merged into "our plan"
    text, and change nothing until Tomas picks.
22. **Short replies:** the decision first, at most one table.

**The story is frozen at script v4** (55.98 s with the takes). It changes only if the people at the board (S3) do not
laugh or do not understand.

**From here** (replaces the open part of §3 until S3):

| # | Step | Output | Stop |
|---|---|---|---|
| 1 | push, PR | the five local E17 commits on main | Tomas merges |
| 2 | the three staging questions | the socket, Pam's start, the robot at its station | Tomas's answers |
| 3 | shot plan v2 | aligned to script v4; machine states incl. destroyed; the cord; the G2 reaction column and inserts; M2/E closer; CCTV full frame | Tomas looks |
| 4 | **talking board (P4)** | real rigs, a key per shot, cut to the takes: 540 with sound | **S3**: 2–3 people (where did you laugh; what would you show someone) |
| 5 | assets, after the board only | the cigar insert, the wide exterior with the smoke (a Gemini brief for Tomas), the destroyed machine, CCTV | as P5 |
| 6 | P5–P8 | as §3 | E16's master still blocks P5 on |


## 1. Where E17 stands (16 Dec), against process v2

| # | Stage | State |
|---|---|---|
| 0 | Start | branch, folder, ledger ✓. Canon read ✓ except **E16 as built** — no master yet (blocker) |
| 0.5 | Concept | **closed at v5** (7 changes on a budget of 3; each has its why in the ledger). Stop 1 passed on his picks; open items in v5 §7 belong to the script |
| 1 | Script | not started |
| 2 · 2.5 | Voices · talking board | not started |
| 3a | Look (new character looks) | none needed so far (no new costume); re-check at the script |
| 3b | Sets and props | **studies made ahead of order**: the room after the bang (grill), the CCTV key, the blast cameras, plate B2's stages, the terrace draft. **Frozen** (§2) |
| 4–12 | Scene file → close | not started |

## 2. What the order slip costs, and the rule from here

Process v2 puts sets and props (3b) after the talking board. On E17 they came before the script, most
of them at his request. The cost has already shown once: the terrace (§9) moved the opening and the end,
and D4′ disappeared with everything that would have been drawn for it.

**From here:** the 3b studies stay as they are — kept, not extended, not polished — until the talking
board says which shots survive. The two exceptions are the ones the script needs to exist at all: the
terrace's numbers (D17, **locked 16 Dec**) and B1's three stages if the script keeps B1.

## 3. Phases and stops (from today)

| # | Phase | Output | Pass | Budget | Stop |
|---|---|---|---|---|---|
| **P0** | Tidy | this file; the ledger caught up; `gemini/`, `cameras/`, `src/bb_cams.py` in the repo; concept v5 | `bb_cams.py` rebuilds its plan byte-identical ✓ | — | his word to push |
| **P1** ✓ 16 Dec | Canon catch-up (paper) | his word on: STORYLINE row 17 (now contradicts his picks: soot vs gold, no terrace, no torn tape); `INDEX.md` row 17; `e17-parked-gags.md` rows 1–2 → retired; E16 concept §5 (the drop moves to E17). D17 locked 16 Dec | the two repos' STORYLINE versions named | 1 | **S0** |
| **P2** ✓ 16 Dec | Script | `src/bb_scenes.py` → generated `the-big-bang-script-v1.md`; **with it** (process v2 rule 7): the gag map (no gap over 6 s without a physical joke; the terrace pair counted), the canon check (E16 as built, if mastered; otherwise named as missing), the hand-jobs table (v5 §8). Closes D6 (provisional) and D9 (D5, D7, D12–D14, D17–D20 closed by the 16 Dec grills; the source is concept v5 + v6) | G0 (the 0:01 joke named with its frame), G1 (v5 §5), line budget (10), every turn an action | 4 | **S1** |
| **P3** | Voices | phoneme check; auditions; dry takes; timing JSON | every take heard in the mix, word by word; the real length | — | **S2** |
| **P4** | Talking board | board frames at sketch level on the real rigs, cut to the takes; the people test (§4) | 2–3 people, sound on; 3 cold agents on frames | 2 | **S3** |
| **P5** | Sets and props (3b) | the surviving shots only: terrace lock, the room's post-bang states, props sheets (cup, invoice, torn tape, wad, APPROVED page), B1 stages | earlier work md5-identical; set_gate with E17's marks; silhouettes for pending hand rows | 3 per sheet | per sheet |
| **P6** | Scene file and board | key frame per shot, generated; the hardest beats alone first: **the seam (terrace → terrace)**, **the bang's three keys**, **Pam's crossing** | G2, G3, `set_gate`, hand gate, prop gate; G4 on the whole board with the loop question | 3 | **S4** |
| **P7** | Animation, by risk | segment renders: (1) the seam and the 0:01 pair, (2) the bang and the aftermath, (3) Don's reading (held keys), (4) the rest | all gates on every drawing; `motion_gate`, `loop_gate` (lesson 294) | 3 per segment | per segment |
| **P8** | Rough cut · polish · master · close | as E16's P6–P8: 540 with sound, numbered fix lists, 1080 master, cover, film doc as built, lessons, INDEX / STORYLINE / CANON rows (the terrace as a set), tag `uptimez-the-big-bang-17` | G5 on the final AAC; the series font present (lesson 296); cover at 120 px | 5 polish | **S5**, **S6** |

**Blocker:** P5 onward needs E16's master (the canon read of E16 *as built*). P1–P4 run now.

## 4. Deferred-reads register (closes at the talking board, or is cut / escalated)

| # | Read | Question for the people | If it fails twice |
|---|---|---|---|
| R1 | P1 Don reads, not decides, because Father watches | "What was funny about Don?" → *impressing his father instead of doing his job* | options with pictures |
| R2 | P2 one approval would have stopped the machine | "Could it have been prevented?" → *yes, repeatedly* | the panel insert held longer |
| R3 | P4 Pam crosses for the Client | "Why did Pam cross?" | her direction of travel |
| R4 | P7 the empty throne = Don is gone | "What happened to Don?" | the page landing on the seat, held |
| R5 | P8 the Client lives | "Did the Client survive?" | the soot cough, in picture |
| R6 | **P9 the terrace frame** | "What changed between the first and the last shot?" → *the smoke: something happened below — Don is gone* | the smoke denser, the end held longer |
| R7 | The $80 invoice reads as the cause — on the way out, not the way in | "What did the old man throw off the roof?" | — (it is meant to be missed first) |
| R8 | Father stays deniable | "Did Father plan it?" → *uncertain* is the pass; *yes* is a fail | the line is changed, not the staging |
| R9 | Dark comedy, not slapstick | "What was the funniest moment?" — if everyone names the explosion, the film has failed | back to the script |
| R11 | **P10 the Client chooses Father** | "Who did the Client go to after the blast, and why?" → *Father: the money* | his head-turn from Don's shoes to Father, held |
| | *20 Dec, Tomas: R11 dropped as a must (failed with 2 AI viewers; the exit already shows the Client leading Father out). P7 starts with segment 1 while S3 (people with sound) runs alongside; P5 only for the shots that need new sets or props* | | |
| R10 | Pace | "Where did it get slow?" | trim at the script |

## 5. What every stop sends

1. The file and one line on what changed.
2. Gates with evidence, and what was **not** checked.
3. The ledger's rows since the last stop, with budget counts.
4. Open decisions as multiple choice, recommended first.
5. Risks seen on rereading.

## 6. Done means

A master that passes every gate, read correctly by three cold viewers on the protect list (P1–P9), judged
funny at the end by the talking-board people, with the ledger showing every over-budget version's reason,
every picture made for it in the repo, and nothing approved broken on the way.

## 7. P4b: board v4 (20 Dec; Tomas: "įžanga užsitęsia ... plan detailed, įtrauk į procesą")

Source: outside audit 2 of board v3 (7.2/10, "Reikalinga V4") and Tomas's own read: the opening drags. Triage in
the chat of 20 Dec (OK / partial / fail / disagree). The causes behind most points: (1) **no state is kept per shot**
(the page, the Client's soot, the room after the bang are drawn shot by shot), (2) **the opening and the cause chain
run long and unclear**, (3) **15 shots are still still keys** (that is P5/P6 work, not this pass). Board budget: 2;
v3 was the third, v4 is the fourth (over budget: the reason is this audit and the shots made on 19 Dec).

Order: each step is built, shown as stills or a strip, and waits for his word before the next.

| # | Step | What changes | Output (shown first) | Pass | Stop |
|---|---|---|---|---|---|
| **V4.1** | The opening, ~12.8 → ~7.5 s | 1.1a starts with the bill already burning, the cigar lit within 1.0 s (cut 2.4 → 1.0); 1.2's take sped up between its beats (×1.8–2): the bill let go → the hem catches → **one** stamp (the second cut); a 4-frame punch-in (×1.3) on the stamp with a hit; 1.3 the gap between "I will kill him." and "He never pays for anything." 0.5 → 0.15 s, the shot ends on the line. No smoke at the start (it would give the ending away) | a 10 fps strip and the 8 s clip with sound | the first physical action in frame by 0.3 s and the bill on the shoe by ~1.5 s (lesson: the first joke by 0:01); 2 cold agents on the strip tell back "the old man burns the bill, drops it, the other stamps it out"; the takes are never cut inside a word | **S3a** |
| **V4.2** | One STATE per shot, and a gate | `bb_state.py`: per shot the page (`offer` / `offer_signed`), the Client (`clean` / `soot`), the room (`whole` / `blown`), Don (`there` / `shoes`); every key and clip lists the state it shows; `state_gate` fails a shot whose drawing disagrees, and a change of state with no shot that causes it | the state table (one screen) + the shots that change | the gate fails a planted case (7.2 holding an unsigned OFFER after 7.1) before it passes the board | his word on the table (**D-V4-1** below) |
| **V4.3** | The cause on screen, without sound (R2) | Don signs **the OFFER** (the signature and a red APPROVED stamp on the same page, kept in 7.2 and 9.1); the shutdown request is a thing in the picture, never signed: **D-V4-2** below | stills of 5.1, 5.2, 7.1, 7.2 | 2 cold agents, frames only: "why didn't the robot pull the plug?" → *nobody approved it; Don signed something else* | **S3b** |
| **V4.4** | The room after the bang | 9.5 (and every shot after 8.1) in the `blown` state: the throne sooted, REVIEW TOMORROW burnt at the edge, smoke drawn as the burst's (one smoke style: the code puffs of 2.2 / 10.1) | stills of 9.5 and the aftermath shots | `state_gate`; one smoke function for every smoke in the film | with V4.3 |
| **V4.5** | Reactions, at board level | each still shot gets 2–3 keys of eyes and head only (the 2.4 method): Don's eyes on the page, never the machine; the Client machine → Don → the machine; Father turns away (7.3, D9); the robot's visor stays happy; Sofía steps back (4.1) | a sheet: one row per shot, its keys | no new gesture without its silhouette test (rules §0); faces never covered | with V4.3 |
| **V4.6** | The robot's last line (9.5) | **D-V4-3** below: keep "Human approval required." (the script's runner, the third time) or test "Incident successfully logged." | — | his pick; if B, the voice take and a mute read | his pick |
| **V4.7** | Sequence D, measured first | the white flash's length and the burst's beats measured on the clip; a cut only where a beat is empty (B/C/D were his picks) | the measurements + a strip of any proposed trim | nothing of B/C/D's picks removed without his word | his pick |
| **V4.8** | Board v4 and the people test | all the above in `bb_talkboard3.py` (the timing moved, never edited by hand); then the people test of §4 (R1–R11 + **R12** below), 2–3 people with sound | `bb_talkboard_v4.mp4` + the question sheet | target 50–55 s (the audit's 45–48 only with V4.7); R1–R12 read | **S3** |

**Decisions for Tomas (asked one at a time, recommended first, before the step that needs them):**
- **D-V4-1, the Client's look — closed 20 Dec: A** (corrected the same day, Tomas: "o kaip bus su scena ant stogo?"). The black on him is not soot: it is his canon garage oil (`client_ps`, since E14 *Pick a Side*: the oily arms, the black handprint on the shirt, the red rag over his shoulder), worn on the terrace and in 2.2 and 6.2; the board's 2.3–2.4 keys drew him without it. A: the oil in every shot, the terrace included, and real soot (grey dust, the cough, R5) only after 8.1 (recommended: the canon, and the terrace needs no change) · B: clean before the bang, oil gone everywhere (would change the terrace and his canon look) · C: as now.
- **D-V4-2, the shutdown request in the picture.** A: the robot's visor shows a small "SHUTDOWN? → APPROVE" card toward Don in 5.2 and 7.1, unanswered (recommended: no new prop, the robot's own screen) · B: a paper the robot holds out, Don signs the OFFER instead · C: the panel's SHUTDOWN? insert (5.1) held longer (R2's fallback).
- **D-V4-3, 9.5 — closed 20 Dec: A** (Tomas). A: keep "Human approval required." (the third time; recommended: the script's runner) · B: "Incident successfully logged." (the audit's) · C: test both on cold agents.

**Added to the deferred-reads register (§4):**

| # | Read | Question for the people | If it fails twice |
|---|---|---|---|
| R12 | Don signed the OFFER, not the shutdown | "What did Don sign?" → *the deal / the offer, not the machine* | the stamp bigger; the visor card held |

## 8. P7b: more lines, more motion (20 Dec; Tomas: "čia mažai replikų, mažai judesio, kodėl taip? /grill-me")

Segment 3 played as held keys with one line: the middle reads as a slideshow. Grill picks (20 Dec): **Mixed**
(code motion everywhere, Runway only where a body must act); Runway beats **7.1, 5.1, 4.1, 2.3**; **2 short new
lines** (2.3 the Client "Sign here.", 7.1 Don "Done."); code motion = **the machine escalating, camera
push/pans, head and body, blinks**.

Before any of it: **asset library v2** in the canon (DITreneris/uptimez `docs/asset-library-v2-plan.md`, branch
`asset-library-v2`): Gemini 4×4 sheets per person for **S** signing and the pen, **H** two-person handovers, **W**
side walks, **T** turnarounds. A film key takes a hand, a pen or a turn from these cells (pixels, by paint), never
redrawn in code; a new gesture still needs its silhouette test.

| # | Step | Output (shown first) | Pass | Stop |
|---|---|---|---|---|
| **P7b.1** ✓ 20 Dec | Asset library v2: S, H, W, T for Don, the Client, Father, Sofía, Pam (Mom and the guards later; the Client's W redo) | the sheets + one overview per set | faces hold from every side; badges from sheets never used | his word, then commit |
| **P7b.2** | The two lines | script v6, two takes each, the timing file patched for these lines only (never regenerated) | heard 3/3 in the mix | his word |
| **P7b.3** | Runway beats 7.1, 5.1, 4.1, 2.3, one at a time | per beat: key + prompt + **the price**, then his approval; the take; the lips/arms fixes on it | canon hands from the library; no badge; the beat reads mute (2 cold agents) | **his approval of each price before Generate** |
| **P7b.4** | Code motion 2.4, 3.2, 3.3, 5.4, 5.5, 6.3, 7.2, 7.3 | strips per shot | motion_gate; no still over 1.5 s without a move | per segment |
| **P7b.5** | Board v5 and the people test (S3) | `bb_talkboard_v5.mp4` | R1–R12 | **S3** |

Credits: ~283 left (19 Dec); four beats at Seedance 4 s 720p = 512, more with retries: a cheaper model or fewer
beats is his pick when P7b.3 starts.

## 9. P7: animation (21 Dec; Tomas: "eik prie animacijos, geriausios praktikos, žiūrėk mūsų repo")

Picks (21 Dec): the order **by risk, the climax first**; 1080 for the Runway takes: **test first, decide after**.

Baseline on board v6.1 (`tools/motion_gate.py`, `tools/loop_gate.py`, lesson 1580 "static gates green does not mean
alive"): M1 FAIL (44 still frames at 37.8 s, 9.5; 58 % of frames still), M2 FAIL (171 windows of digital silence),
loop L6 board-level (540, no BT.709 tags, −25 LUFS: master items).

| Seg | What | Repo practice it follows | Pass |
|---|---|---|---|
| 1 | the climax 7.1–7.3: "Done." on his mouth; 7.2 a take (proud ^^ → eyes open still smiling → wide eyes to the machine, the smile frozen, held) → Father turns | lesson 525 (anticipation, accent, settle, hold ≥ 0.5 s); 15 drawings/s for acting | strip at 10 fps; two cold viewers on the beat |
| 2 | life in the still keys and frozen holds (4.1, 5.1, the dials 3.1i/5.5, 9.5's 44 frames) | motion_gate M1 ≤ 30 frames; blinks 2–6 s, darts 0.25–0.5 s (lesson 963) | M1 pass |
| 3 | sound after the bang (ringing, debris, the extinguisher), room tone under everything | M2: no digital zero (lesson 285); the robot's voice clean and the same three times | M2 pass |
| 4 | the 1080 master: code shots re-rendered at 2×; Runway 720p takes by the tested route; BT.709; −14 to −16 LUFS, ≤ −1 dBTP | rules §G5; production stage 7 | loop_gate + motion_gate + G5 |
