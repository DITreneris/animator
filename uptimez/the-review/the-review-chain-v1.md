# Approved. (E16): paper pass v1 (P1, 14 Dec): chain, gag map, E15 as built, trim

Process: [`the-review-process-v1.md`](the-review-process-v1.md) (D0–D3 = A, 14 Dec). Source: script v5 (generated, 52 shots, 74.3 s, `rv_timing_v1.json`) and E15 as built on `main` a497fc0 (`src/da_split.py`, `da_split_end.py`, split plan v1). Nothing drawn. **Stop S1.**

## (a) The chain: therefore / but

| # | Beat | Time now | Link to the next |
|---|---|---|---|
| 1 | The robot pulls the card, the throne rolls, Don falls asleep onto the floor and raises his cup | 0.0–3.7 | **but** Pam turns the page (she won't serve him) |
| 2 | Father arrives for the review on a cheap chair; the Client fixes it unasked | 4.9–9.8 | **therefore** Father warms to the Client; the review is TODAY |
| 3 | Sofía sits in the throne: refused. The robot offers its report: refused | 10.6–14.0 | **therefore** the robot shows POSITION VACANT, **but** Sofía takes its HR card and sends it to the corner (tear, NOTED.) |
| 4 | Don, to prove himself with Father watching, makes coffee alone | 18.8–24.7 | **but** he approves the machine blind: **therefore** it goes dangerous |
| 5 | The Client hears the tick, drops, catches Pam's mug | 27.3–29.3 | **therefore** Father nearly chooses him ("Good hands."); Don looks at his own hands |
| 6 | Pam: "Did anyone review the business?" | 37.9 | **therefore** the robot comes back: "Yes." |
| 7 | The report floods Don; the unpaid $80; UPTIME 100% vs Don nodding off; SALARY $0 | 41.2–50.7 | **therefore** Father doubts; **but** Don thinks Father admires the throne ("It reclines.") |
| 8 | The robot sits in the throne: HUMAN APPROVAL REQUIRED; Father can't approve: APPROVER: CEO | 56.7–59.3 | **therefore** everyone turns to Don |
| 9 | Don reads for the first time, hovers, pulls back: 2 s of silence | 60.3–65.9 | **therefore** the robot leaves the throne and Father makes it TOMORROW |
| 10 | Don wedges the card and sleeps on the throne | 69.9–74.3 | **therefore** frame 0 |

**Where the chain is weak:**
- **W1 (beat 3):** Sofía's HR arc feeds nothing until 6.8, and that payoff (she adjusts the card) has no consequence. It is a side thread inside the main line. (The tear and the HR card are closed decisions: kept, only compressed.)
- **W2 (beats 5→6):** "Good hands." → Don's hands → Pam's line: three quiet beats with no physical gag, and Pam's question doesn't come from anything we saw her see (R5).
- **W3 (beat 7):** "There it is." depends on the $49,999 tag, which E15 as built removed (see c1).
- **W4 (beat 9):** WHY Don holds back (to keep the chair) has never read in stills (R1). It is the film's point.

## (b) Gag map

Physical gags (readable without sound) and their times; ★ = strong.

| Time | Gag |
|---|---|
| 0.6 ★ | the throne rolls out from under sleeping Don |
| 1.6 ★ | flat on his back, the baby-bird cup |
| 3.7 | Pam turns the page |
| 8.6 | Father leans hard; the cheap chair doesn't budge |
| 10.6 | Sofía sits; the palm says no |
| 14.8 | Sofía unpins the robot's HR card, pins it on herself |
| 17.0 | the oil tear → NOTED. |
| 20.2 | the filter in upside down |
| 24.7 | the blind jab: "Approved." |
| 27.9 ★ | the dive and the mug caught on his palm, steam where his head was |
| 29.3 ★ | the tar glug; the spoon stands up |
| 42.3 ★ | the report floods out over Don's shoes, pushes him back |
| 48.3 | UPTIME 100% → Don nods off |
| 53.2 | "It reclines." with the tilt |
| 56.7 ★ | the robot in the gold throne |
| 66.7 | the robot rises stiffly |

**Gaps over 6 s without a physical gag:** 29.3 → 42.3 (**13.0 s**: Acts IV and the start of V), 56.7 → 66.7 (10.0 s: the silence, intentional, judged at P2).
**Gaps over 8 s between spoken lines:** 5.8 → 15.7 (9.9), 25.2 → 35.1 (9.9), 41.5 → 51.5 (10.0), 53.8 → 74.3 (20.5; Act VI is silent by design).

**The 13 s sag (29.3–42.3)** is the one to fix on paper. Concept v7.1 had a physical gag here that the script dropped: **Don, petty, nudges the Client's card crooked with one finger; Father straightens it without looking** (one finger each, both existing rows: `point`/`press`; 0.8 s inside 4.1, no new shot). Option in S1-D6.

## (c) E15 as built vs E16 (15b is not mastered: re-run this at 15b's master)

| # | Item | E15 as built (`main`) | E16 now | Proposal |
|---|---|---|---|---|
| c1 | **The tag at the crown** | `da_split.review_front()`: from 15a 0:07 on, **REVIEW TOMORROW hangs at the crown where $49,999 hung; the price is not drawn** (Tomas, 13 Dec: "replace the tag, not two") | $49,999 on the crown **and** REVIEW on the throne's back; 5.9 needs the price | **S1-D4** |
| c2 | **People's name badges** | `ds.no_badges()` in every 15a/15b shot; only the robot keeps its HR card | Don wears a DON badge (board 3.2, 6.4–6.7) | badges off in E16 (follow E15); the HR card stays the only badge, so its move to Sofía reads more |
| c3 | Pam's star badge / Don's star (15b 6.4, 7.2) | on Don at 15b's end | absent | E16 is the next night: no star (new day, as Sofía's new outfit). Confirm at 15b master |
| c4 | Pam's mug | mustard, "PAM" lettered where the mug is big (8 Dec rule) | plain mustard; big in 3.7 cut-in | "PAM" on it in the 3.7 cut-in only (the same rule) |
| c5 | The robot's voice | speaks in 15a/15b ("Four cents each.", "It's racism!", "Threat logged.") | "Yes." only | **D3 = A: keep "Yes." only** (decided) |
| c6 | The Client | clean, no rag | `CLIENT_NO_RAG` | match |
| c7 | Sofía | v5, job-interview look | CEO suit over v5 | match (next day, new outfit, decided 28 Nov) |
| c8 | Tape and roll | the roll lives on (15a sticks to Don's shoe; 15b the tug) | the tape whole, no roll in shot | match (decided 28 Nov: the tape as E15's frames show it); the roll: check at 15b master whether it must be seen |
| c9 | Bubbles | series look (`speech.series_look()`), `speech_gate` | **none on the board** | all 11 lines in the series bubbles at P2; `speech_gate` 0 |
| c10 | Hands edition | E15 on its own pins | `rv_hands.setup()` wires modules directly, no edition | **D2 = A:** current edition at P4 (incl. `sheet_hold`, film-size `handle_grip` for 3.7 and the paper holds) |

## (d) Trim

Computed from the timing file. Line shots keep their takes (no line shortened); the 2 s silence untouched; holds stay ≥ 0.5 s.

| Act | Now | Proposal | How |
|---|---|---|---|
| I | 10.6 | 9.7 | trims inside 1.3, 1.5, 1.6 |
| II | 8.2 | 6.8 | 2.2 folded into 2.1 (she sits, is refused, her eyes go to the robot as she rises); 2.7 cut (2.6 ends on it rolling away) |
| III | 14.1 | 10.1 | 3.1 cut (Don is at the counter; the crossing back at 3.9 stays); 3.3 2.07→1.2; 3.5, 3.9 trimmed; 3.10 cut (3.9 holds on Father not touching it) |
| IV | 8.3 | 7.1 | 4.1, 4.3 trimmed; 4.5 cut |
| V | 15.5 | 11.3 | 5.5 folded into 5.3 (takes it, pockets it); 5.4, 5.11 trimmed; **5.9 cut if D4 = A** |
| VI | 13.2 | 11.6 | 6.3, 6.9, 6.10 trimmed; 6.8 (Sofía and the HR card) moved **inside** the 2 s silence as a cut-away, the silence still 2.0 s |
| VII | 4.4 | 3.8 | 7.1 2.4→1.8 |
| **Total** | **74.3** | **60.4** | 8 shots cut or folded, 16 trimmed |

**~50 s (D1 = A) is not reachable without cutting lines.** The remaining ~10 s sit in line shots and closed beats. The candidates, by cost:

| Cut | Saves | Cost |
|---|---|---|
| "I usually delegate." (3.2 → a 1.2 s filter gag, no line) | 1.25 s | loses a verbal joke; the filter stays |
| "We'll be in touch." (2.5 → 1.2 s) | 1.0 s | Sofía mute (she was mute in E15 too) |
| Act II compressed to one shot (Sofía refused, the robot refused, the HR card taken; POSITION VACANT inside it) | ~3 s | the tear and NOTED. stay (closed); 2.3/2.4 merge |
| "It reclines." (5.10) | 2.1 s | loses the misread joke and Don's last verbal gag before the silence |
| Act III's 3.3 insert merged into 3.4 (the panel legible in 3.4's frame) | 1.2 s | **protect-list 1 risk:** both screens must read as the same drawing |

## (e) The deferred reads after this pass

R3 (the robot's pull) and R10 (the loop) are motion; R1, R2, R4, R5, R9 are faces and staging the talking board will show still. **The talking board can only test reading and laughs with frames that exist**; R4 and R9 have no face yet (the rig has no approving smile). If D4 = A, R9 goes with 5.9.

## Decisions at S1

- **D4 the price tag** (c1): **A** follow E15: REVIEW TOMORROW at the crown, Father flips it there (1.7, 6.10), Don unhooks it there (7.1); **5.9 cut**; SALARY $0 → Father straightens in his cheap chair and looks at the throne → "It reclines." (recommended: one tag, no new prop, −2.5 s, closes W3 and R9) · **B** the price comes back: Father lifts the REVIEW ticket at 1.7 and $49,999 is under it (two tags on one cord: a new prop state, sheet first) · **C** the robot's screen does it: SALARY $0 then THRONE $49,999 (one more screen text; 5.9 stays as a line).
- **D5 length:** **A** take the 60.4 s trim + the two cheapest line cuts ("I usually delegate.", "We'll be in touch.") ≈ 58 s, judge the rest at the talking board (recommended) · **B** the trim only, 60.4 s · **C** push to ~50 s now with Act II in one shot and "It reclines." cut.
- **D6 the 13 s sag:** **A** restore the concept's card nudge (Don pushes the Client's card crooked, Father straightens it without looking; inside 4.1, +0.8 s) (recommended) · **B** leave it to the talking board.
- **D7 name badges** (c2): **A** off, as E15 (recommended) · **B** keep Don's.

After S1: script v6 generated from `rv_scenes.py` with the picks (no drawing), then the talking board (P2) from board v2 frames, cut to the takes, with bubbles.
