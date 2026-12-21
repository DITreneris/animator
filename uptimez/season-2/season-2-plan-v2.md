# Season 2 (*On the House*) · production plan v2 (21 Dec 2026)

Paper only. Replaces **§6 "Next ten actions"** of `season-2-audit-and-plan-v1.md` and **§4–§5** (build order, open)
of `season-2-asset-plan-01-09-v1.md`; their other sections stand. Built from concept v4 (D31–D46), dialogue matrix
v2, the G3 plan (`gags/g3-throne-height-plan-v1.md`), the E08 setup (`episodes/08-good-judgement/e08-setup-v1.md`) and
Tomas's picks of 21 Dec. **E01 runs on its own track** (Tomas, 21 Dec) and is not planned here; this plan is E02–E18.

Status words: **DONE** (Tomas said so), **LOCKED**, **DRAFT** (on paper or a sheet, not approved), **TODO**, **OPEN**
(a decision for Tomas), **BLOCKED** (waits on another row).

---

## 1. Where the season stands (21 Dec, evening)

| Area | State |
|---|---|
| Story | concept v3 D1–D30 + v4 D31–D46: the spine is closed (how Pam wins, how the Client wins, the opponent, the evidence, the live Fight Night, the ring's place, the car, Father, Mom, tiers, MUST gags) |
| Visual spine | 7 running gags G1–G7 (concept v4 §2); 4 MUST gags from the Top 100 (D45) |
| Verbal spine | line bank L1–L15 (dialogue matrix v2 §7); L10, L11, L12, L14 picked |
| Sets | LOCKED: hall split D, CEO office V1, club warm/noir, press A. DRAFT: E08 office + hall setup v1, terrace. TODO: the ring (D39), the hall-side reaction framing (R3), the sale, the cell, the car |
| Process | process v2 per film; the dialogue pipeline D1–D5 (matrix §5) not yet piloted |

## 2. Picked today, not yet in concept v4 (to write in as D47–D53, on Tomas's word)

| # | Decision | From |
|---|---|---|
| D47 | **The S2 throne is Don's brown executive chair D** (`da_s8.chair` "D"), not the gold throne. Correction to v4: the canon gold throne *has* a height lever and gas lift (down only); v4 said it had none | grill 21 Dec (B) |
| D48 | **E08's height gag gets its own setup**; the CEO office V1 stays as locked. The setup: the S8 office, **front view**, no TV, the throne at x 170, chair L at x 380; chair D kept as canon (no polish) | grill 21 Dec (A, A, A) |
| D49 | **Heights:** REST throne +16 / chair L −30, GAG +40 / −80; rise only in the office + hall version, V1 drop only | E08 setup v1 + the outside review (triaged) |
| D50 | **The S8 rule for the office + hall version:** two stories in one frame; the hall through the glass is never empty | *The Double Agent* S8, 21 Dec |
| D51 | **The reverse device:** the hall acts, the office watches; **two shots**: the hall action, then the reaction **through the office glass from the hall side** | grill 21 Dec (D, C, A) |
| D52 | **The watchers are Father + the Client**, a fixed pair with a reaction library (3–4 faces each) | grill 21 Dec (A) |
| D53 | **The reverse device runs in E05, E06, E07, E09** (MENTIONED forehead · Pam the lucky charm · *THE CUSTOMER* · Father watches Don's fame → E10) | grill 21 Dec |

## 3. Open decisions (one grill, in this order)

| # | Question | Unblocks |
|---|---|---|
| Q1 | **E09 load:** it now holds the G3 reminder (office + hall), the reverse device (Father watches Don) and G1 in the hall. Keep all three, or move one (the G3 reminder to E11? no: E11 is the club) | the E09 board |
| Q2 | G3-1: the hall in E08 / E09: Pam's coffee (G1) or Don | E08 setup v2 |
| Q3 | G3-2: **Ruby in E08** (no TV in its setup): a short V1 insert / Ruby on a phone in the hall / elsewhere | Ruby gate for 08 |
| Q4 | G3-3: keep E14's reversal (the throne drops under Sofía) | E14 |
| Q5 | G3-4: Sofía's chair stays at −80 from E08 into E09 | E09 |
| Q6 | N6: Ruby's slot in each of 04–12 (concept v4 §3 column) → `ruby-season-plan.json` | the Ruby gate |
| Q7 | The reaction library: which 3–4 faces each for Father and the Client | WP5.1 |
| Q8 | N5 (E14 wrench), N8 (E18 0:01), N9 (Pam's proverb each episode), O18 (bad people beyond the bodyguards) | E14, E18, dialogue |
| Q9 | SHOULD gags N15–N19, COULD N20–N21; bank payoffs L1, L5, L13, L15 drafts | boards |
| Q10 | The voice sheet's "how they talk" column, one card per character | dialogue D2 |

## 4. Work packages

Every drawing step ends on **one still sheet at 540 and 270 px, sent, and a stop for "tinka"** (no render before the
.png; two failed tries at the same spot → options with pictures). Hands: the uptimez canon and the Gemini libraries
first, every time. Nothing is committed before "tinka".

### WP0 · Paper sync (now, no drawing)

| # | Task | Output |
|---|---|---|
| 0.1 | Write D47–D53 into concept v4 §0; fix the throne-lever sentence in v4 §1.2 and §7 | concept v4 |
| 0.2 | Mark G3 rows in concept v4 §3 (E08, E09, E14, E18) and the reverse device rows (E05, E06, E07, E09) | concept v4 §3 |
| 0.3 | Commit + push the day's paper: concept v4, G3 plan, E08 setup v1, this plan; the two sheet scripts (`props/throne_height_sheet_v1.py`, `episodes/08-good-judgement/e08_setup_sheet_v1.py`) | branch `uptimez-season-2-concept-v3` |

### WP1 · Decisions (Tomas, one grill): §3 Q1–Q10

### WP2 · Canon writes (S0.2, still TODO from plan v1)

| # | Task | Where |
|---|---|---|
| 2.1 | STORYLINE v4: the season 2 section (D1–D53 that are story; cast season 2 lines; Ruby; the throne is chair D) | `DITreneris/uptimez` STORYLINE.md |
| 2.2 | CANON.md rows: chair D as the S2 throne, chair L, the gas column state, the split sets, the ring | `DITreneris/uptimez` CANON.md |

### WP3 · Sets (one page + one sheet each)

| # | Set | First need | Builds on | State |
|---|---|---|---|---|
| 3.1 | **E08 office + hall setup v2:** v1 + the hall through the glass at hall scale (0.36–0.40, `da_s8.far_room`'s way) | E08 | e08_setup_sheet_v1 | DRAFT → **after Q2** |
| 3.2 | **The reaction framing:** hall-side camera on the CEO office glass; Father + the Client's two marks behind it; glass tint, jambs, blinds, reflections | E05 | `da_s8.glass`, `blinds_tidy`, office_s2 wall | TODO |
| 3.3 | **Ruby's studio lock page** (DOWNTIME re-dress C + the P5 master) | E02 | approved pieces (20 Dec) | DRAFT → page |
| 3.4 | **The sale template** (K1) + neighbour backgrounds | E04 | location-pack S, `bld_set` facades | TODO |
| 3.5 | **The ring** in the Pam-Cat room (D39): two ropes, Don's corner, the betting-table insert, four cameras | E13 | club noir set (LOCKED) | TODO |
| 3.6 | The terrace lock | E03 | `series/terrace-set.md` (DRAFT) | DRAFT |
| 3.7 | The cell, the car (K6, K7) | E18 | location-pack | TODO |

### WP4 · Props (prop sheet first: the thing, its silhouette, in the shot, 270 px)

| # | Prop / state | First need | State |
|---|---|---|---|
| 4.1 | Throne height: chair D + gas column (rise), chair L (drop); V1 drop state for E14 | E08 | DRAFT (sheet v1 sent; setup sheet v1 sent) |
| 4.2 | The counter state (on the robot / the hall screen) | E05 | TODO |
| 4.3 | MENTIONED stamp on a forehead (N12) | E05 | TODO (template EXISTS) |
| 4.4 | Contract (client + CEO copy) + the series pen; the stack | E04 | TODO (pen OPEN in asset library v2) |
| 4.5 | Confetti cannon fire state (*THE CUSTOMER*) | E07 | EXISTS (*The Onboarding*): check |
| 4.6 | APPROVAL REQUIRED screen, frozen / extended / recoil fist | E13 | TODO |
| 4.7 | The squeak mark (`fx.scratch`) + the oil can on the robot | E13 | EXISTS: placement sheet |
| 4.8 | Bodyguard sunglasses crooked L / R | E13 | TODO (two states) |
| 4.9 | Purple chip, mug over the chip, the red fob | E13 | TODO |

### WP5 · Cast and libraries (Gemini, with the rig's own arms + hand examples)

| # | What | First need | State |
|---|---|---|---|
| 5.1 | **Reaction library: Father + the Client behind the glass**, 3–4 faces each (after Q7) | E05 | TODO |
| 5.2 | Sofía and the Client **seated, front**, for E08 (mirror poses: legs crossed, hands folded, leaning back; looking up / down) | E08 | TODO |
| 5.3 | Pam's mug cycle (lift / stop / lower) + at the robot, hall scale | E05 | TODO |
| 5.4 | Don's thumb insert (Approve) | E04 | TODO |
| 5.5 | Ruby LIVE ON / OFF pair | E03 | library EXISTS: pick the pair |
| 5.6 | Mom, one reaction (E02, D43) | E02 | TODO (no Gemini library) |
| 5.7 | Season looks S0.5 (restored Don, the Client as CEO) | before any final | TODO |
| 5.8 | Neighbours #1, #2 (the buyers) | E04 | TODO |

### WP6 · Dialogue

| # | Task | State |
|---|---|---|
| 6.1 | Bank takes for the PICKED lines (L1–L4, L6–L8, L10–L14) once, Kokoro the repo's way, dry; Tomas picks each | TODO |
| 6.2 | Pilot the pipeline D1–D5 on **E07 (*THE CUSTOMER* + G1 + the reverse device)** | TODO |
| 6.3 | `split/dialogue_gate.py` after the pilot (blind names, counts, voice rules incl. D46, bubble, ledger) | TODO |

### WP7 · Proof before boards

| # | Test | State |
|---|---|---|
| 7.1 | The five silent tests (concept v4 §8) at 270 × 480, cold-viewer mute test | TODO |
| 7.2 | **Two more:** the throne height (REST vs GAG, Sofía's eyes up) and the reverse device (hall action → the watchers' one face) | TODO |

### WP8 · Gates to add (each proven on a known failure first)

| Gate | Fails |
|---|---|
| Height continuity (in `set_gate`) | the throne's height changes across a cut inside one scene; a rise in V1 |
| Hall-not-empty (office + hall version) | the far plane drawn with nobody in it |
| Ruby gate (EXISTS) | fed with Q6's picks |
| Dialogue gate (WP6.3) | as matrix §5 |

## 5. Order (critical path)

| Step | What | Waits on |
|---|---|---|
| 1 | WP0 paper sync + commit | Tomas's word |
| 2 | WP1 grill Q1–Q10 | — |
| 3 | WP2 STORYLINE / CANON rows | 1 |
| 4 | **E02–E05 enablers:** 3.3 studio page, 5.6 Mom, 3.2 reaction framing, 5.1 reaction library, 4.2 counter, 4.3 forehead stamp, 5.3 Pam's mug | 2 (Q6, Q7) |
| 5 | **E04, E06 enablers:** 3.4 sale + neighbours, 4.4 contract + pen, 5.4 thumb | 2 |
| 6 | **E07 dialogue pilot** (6.2) + bank takes (6.1) | 4 |
| 7 | **E08 enablers:** 3.1 setup v2, 5.2 seated poses, 4.1 approved | 2 (Q2, Q3) |
| 8 | WP7 silent tests on the enablers' stills | 4–7 |
| 9 | Episodes E02 → E09 through process v2 (one branch each) | 8 |
| 10 | Act II–III enablers: 3.5 ring, 4.6–4.9, 3.7 cell and car | while 9 runs |

## 6. Episode readiness (E02–E18)

| Ep | Tier | Main assets | Missing before its board |
|---|---|---|---|
| 02 | M | studio, hall split, Mom | 3.3, 5.6 |
| 03 | M | terrace, Ruby C | 3.6, 5.5 |
| 04 | L (template) | sale, contract, pen | 3.4, 4.4, 5.4, 5.8 |
| 05 | L | hall, counter, reverse device | 3.2, 4.2, 4.3, 5.1, 5.3 |
| 06 | L | sale (2nd), reverse device | 3.4 reused, 5.1 |
| 07 | L | hall, robot, confetti, reverse device | 4.5 check, 6.2 pilot |
| 08 | M | E08 setup, office + hall | 3.1, 5.2, Q2, Q3 |
| 09 | M | stack, studio, reverse device, G3 reminder | Q1, Q5 |
| 10–12 | L, L, M | club warm → noir, LIVE CALL, the sign | sign states; Ruby via LIVE CALL |
| 13 | M | ring, bodyguard, chips | 3.5, 4.6–4.9 |
| 14 | L | V1, throne drop, wrench | 4.1 drop state, Q4, Q8 |
| 15 | M | signature, Ruby, the stack | 4.4 |
| 16–17 | M | ring, live, coaster, oil can | 3.5, 4.6–4.9 |
| 18 | M | V1 arrest, throne payoff, cell, car | 3.7, height match to E08 |

## 7. What stays as it was

Process v2 per film; one branch per episode; approved films frozen; renders not committed; Tomas's five stops; the
version budgets (Full as process v2, Template: script 2, board 2, film 3).
