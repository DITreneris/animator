# Approved. (E16): deep audit v1: hands and the road to the master (19 Dec)

Read against: `the-review-process-v1.md` (§0 rules, §2 phases, §7 work list), `the-review-ledger.md` (last row 15 Dec),
script v9 (`rv_scenes9.py`), board v4 rebuilt today from main (`rv_board4_all.py`, 71 stills, 45 in script v9),
DITreneris/uptimez main da929a9 (17 Dec): `docs/rules-hands-and-phones.md`, `docs/cast-pose-library-v1.md`,
`pic_hands/<who>_gemini/`, and `docs/lessons.md` 283, 293, 296, 298, 300, 302. Tomas's rule of 19 Dec: the hands of
Father, the Client, the guards and Sofía are Gemini (cut-outs and the pose libraries), never coded or improvised.

Nothing was changed. This file is the only new file.

---

## 1. Where E16 stands (measured today, not remembered)

| Item | State |
|---|---|
| Script | v9: 45 shots, 55.8 s, 15 lines; `rv_scenes9.py check`: lines, loop, tape, props **PASS**, self-test caught all |
| Board | v4, NIGHT v6 locked; talking board v3b rendered 15 Dec (new hands) |
| S2 (people with sound on v3b) | **not recorded** anywhere (ledger, process, questions v3). The length (~56 s vs the ~50 s target) waits on it |
| Board gates today | **4 stills fail** (§3) |
| Hand size gate | 1 fault: the Client UNMEASURED (H13, open since 15 Dec) |
| Blocker | animation waits for E15's master; E15 is still at rough cut v21 (INDEX row 15) |
| Docs | INDEX row 16 is stale ("next: board v4 … talking board v2"); hand-jobs table is v1 (28 Nov, script v1): it does not describe the film as it is |
| Workspace | Lilita One not installed here: any bubble render must install the fonts first (lesson 296) |

---

## 2. Hands audit, by character

Every hand in the 45 shots of script v9, looked at in full size and at 3x crops (sheets made for this audit, not
committed). "Coded" = `hands_ps` / `canon_hands` functions; "Gemini" = a painted cut-out.

### Father (19 Dec rule: Gemini). Gemini: 1 shot. Coded: 19 shots

| Shot(s) | Job | Now | What it reads as |
|---|---|---|---|
| 5.4 | invoice into the pocket (insert) | **Gemini**, hand and paper one cut-out | good (Tomas "tinka") |
| 1.4a, 6.10b | carrying the folded chair (and the report in 6.10b) | coded `clutch` / fists | small stubs on the chair |
| 1.4b | unfolding the chair | coded | a fist with a cuff |
| 1.7h, 1.7a, 1.7b, 6.10a | pinch on the ticket's cord | coded `pinch` v9 | a ring or a closed fist on the cord (the same "hollow ring" fault that sent Sofía to Gemini) |
| 2.1, 2.3 | raised palm "no" | coded `palm` | reads; still coded |
| 5.3 | takes the invoice in his fingertips | coded | a paw behind the paper, no fingertips |
| 6.2 | finger toward the screen, stops apart | coded `point` | a fist with a nub at 540 |
| 4.2b a/b, 5.2, 5.9, 5.10, 6.1, 6.3a, 6.7b, 6.9 | rest: hanging, or seated on the knees | coded `quiet` | thin, plain; the most visible coded hands in the film (4.2b sits beside the Client's Gemini hand) |

### The Client. Gemini: 5 shots. Coded: 2 shots

| Shot(s) | Job | Now | Note |
|---|---|---|---|
| 3.7b, 3.7c, 3.7i, 4.2b, 6.3b | the mug on one finger + hanging hand | **Gemini** (row "Mug on a finger") | good |
| 3.2, 3.7a | standing, before the catch | coded `quiet` | long and thin: what he rejected. The canon row `client_hands` (Gemini, pose `stand`, 15 Dec) already exists and is not applied here |

### Sofía. Gemini: 2 shots. Coded: 5 shots

| Shot(s) | Job | Now | Note |
|---|---|---|---|
| 2.5, 6.8 | HR card cord + sheet at the hip | **Gemini** patch | good; the gate fails only because the patch is not declared to it (§3) |
| 2.1, 2.3 | seated in the throne with the clipboard | coded, **one hand missing** | the clipboard floats at her chest: a real fault |
| 2.5i | insert: unclips the HR card | coded `pinch` | a claw on the card, the exact fault fixed in 2.5 |
| 5.1, 6.3a | standing, hands hanging | coded `quiet` | the row `sofia_hands` (Gemini, pose `stand`, red manicure) exists and is not applied |

### Don, Pam, the robot

Coded `hands_ps` everywhere: that is still the canon for them (the 19 Dec rule names Father, the Client, the guards and
Sofía; Don's and Pam's Gemini libraries exist as reference). One reading fault to report, not to fix:
**5.10**: the job is "his palm on the back's gold edge, he tilts it back"; the hand is drawn as a raised fist against
the throne and reads as a punch. 1.2 (Don's fist round the mug) is Tomas's lock. The robot's gripper is fine.

### Count

Gemini cast hands that are still coded: **26 shot appearances** (Father 19, Client 2, Sofía 5). Of the jobs, most
repeat: Father has 7 distinct holds, Sofía 2, the Client 1 (already painted). By lesson 293 (one prop, one hold, all
shots or none), that is **about 10 Gemini paints, not 26**.

---

## 3. Gate faults on main today (rule §0.6: a stop)

| Still | Fault | Cause |
|---|---|---|
| 2.1 | JOB drawn 6, listed 7 | Sofía's clipboard hand not drawn (`sofia_da.CANON_HANDS_V5` skips the rig's hand where `sofia_ob` marks the pinch, and the pinch is not drawn here) |
| 2.3 | JOB drawn 4, listed 5 | the same |
| 2.5, 6.8 | JOB drawn [], listed 2 × `quiet` | the Gemini patch is pasted on the finished still; the job list still expects her coded hands |

The ledger of 15 Dec says "md5: only 2.5 and 6.8 changed" and "Gates clear"; the gate was not run on 2.1 and 2.3
after that change (lesson 298: green checks that never looked; lesson 283: a gate blind for versions).

---

## 4. The process for the hands (by the canon, step by step)

The rules this rests on: rules page "Look before you draw (16 Dec)" and the Gemini rows (`client_hands`,
`sofia_hands`, the `sheet_hold` insert: "a Gemini hand is cut out with the prop it touches"); lesson 293 (one prop,
one hold; list every shot with the prop first; the hand-over happens in the cut); lesson 300 (Gemini paints only what
the canon has no row for, on that shot's own work frame; then keep its picture and put our hands back; Gemini's bad
nails are replaced, not re-asked); §0.9 (two failed tries: stop, options with pictures).

| # | Step | Out | Stop |
|---|---|---|---|
| H-0 | **Hand-jobs table v2** for script v9: every hand, its job, its canon row, its source (Gemini row / library cell / new paint / coded canon), and every shot that shares the hold | `the-review-hand-jobs-v2.md` | Tomas reads it |
| H-1 | **Gate faults first**: 2.1, 2.3 Sofía's missing hand; the Gemini patches declared to the hand gate (as `rv_board4_hold` logs the Client's) | stills 2.1, 2.3, 2.5, 6.8; gate 0 | "tinka" |
| H-2 | **Rows that already exist, no new paint**: `client_hands` (3.2, 3.7a), `sofia_hands` (5.1, 6.3a) through `ctm_big_hands` (its `_paste` in the rig's own coordinates, opt-in for E16) | 4 stills, before/after sheet | "tinka" |
| H-3 | **New Gemini paints**, one per hold, each on the first shot's own work frame, prompt from the character's library cell: Father rest (hanging + seated), palm "no", cord pinch, invoice fingertips, point, chair + report carry; Sofía seated with the clipboard, the 2.5i insert with the card | per hold: work frame + prompt → Tomas paints → cut-out (with the prop it touches) → every shot of that hold at once | per hold, "tinka" |
| H-4 | **Canon rows** for each new hold in DITreneris/uptimez (as PR #54), then `canon_sync.py --pull` | uptimez PR | merge on his word |
| H-5 | **Gates**: hand gate knows every Gemini cut-out; size gate measures the Client (H13); look at full size and 270 px with the §0.7 checklist | gate 0 on all 45 | — |

Each step writes its ledger row first (§8.1), with "Keičiu: X. Visa kita lieka." before the change.

**Order question (D1 below).** On 14 Dec Tomas picked "talking board first, then hands only for the shots that
survive". S2 has not been recorded, and the length is open: painting ~10 holds before the cut list is final may paint
hands for shots that go. H-0 and H-1 do not depend on S2 and can run now.

---

## 5. Finalization: from here to the master

Process §2 P5–P8 stays the frame; what the films since 14 Dec taught is added (lessons with numbers).

| # | Phase | What | Pass | Stop |
|---|---|---|---|---|
| F0 | **Story lock** | S2: 2–3 people, sound on, talking board v3b, questions v3; then the length (D1 of 14 Dec: ~50 s) and script v10 if cut | answers recorded per register row | **S2**, Tomas |
| F1 | **Hands** | §4 H-0…H-5, survivors only | gates 0; stills "tinka" | per hold |
| F2 | **Motion method per shot** (a table, before any render) | for each moving hand or body: **(a) code** (rigs, held cut-outs riding the rig: `ctm_big_hands._paste`), **(b) held Gemini keys cut between, no in-betweens** (Coming to the Meeting J6, J11: in-betweens read "dirty, double bends"), **(c) Runway 4–5 s from our canon first frame** (lesson 300; skill `runway-shot-from-canon`): only where the motion itself is the shot; reflex and timing gags stay in code (lesson 300: "a reflex gag cannot be prompted") | Tomas picks the column per shot | table "tinka" |
| F3 | **Animation, by risk** (P5) | segments: (1) 0:00–0:01.2 the lever and the fall + the seam 7.1b→7.2→1.1a; (2) 6.1–6.10 the silence (2.0 s untouched); (3) 3.2–3.7 the machine and the hook catch; (4) the rest | `motion_gate`, `loop_gate` (lesson 294), 10 fps strip on every hand action, gates on every drawing | per segment |
| F4 | **Rough cut 540** with the picked takes, dry voices | every table keyed by shot id (effects, lines, lips) checked against the cut; each effect measured alone ≥ 6 dB over the bed (lesson 302); fonts checked (296) | G5; mute test with 3 cold viewers (`cold-viewer-mute-test`) | **S4** |
| F5 | **Polish** | **one working version**: notes collected, fixed together, stills of changed frames first, only the affected span re-rendered; a new version number and full render only on Tomas's word (lesson 302) | each fix seen in the render | — |
| F6 | **Master, cover, close** (P8) | 1080 master; cover by `/cover` (warm gold-red, no green main mass: lesson 299); film doc as built, lessons, INDEX/STORYLINE row 16, CANON rows; `.mp4` never committed | clean-checkout rebuild; cover at 120 px | **S5** |

Housekeeping before F0: INDEX row 16 brought up to date; process §7 "What is left" gets the 19 Dec Gemini rule and this
audit's H-list; the episode branch `uptimez-the-review` recreated from main (E16's work merged in #252) for new
commits; push only when Tomas says.

---

## 6. Decisions for Tomas

| # | Question | A | B | C |
|---|---|---|---|---|
| D1 | Order of S2 and the hands | S2 and the length first, then Gemini hands only for the shots that stay (his 14 Dec pick); H-0, H-1 now | all hands first, S2 after | — |
| D2 | Don and Pam | stay on the coded canon `hands_ps` (canon today) | Gemini too, from their libraries | — |
| D3 | How Gemini hands move | by the F2 table per shot: code / held keys / Runway | held Gemini keys everywhere | Runway for every moving-hand shot |
| D4 | The E15 blocker on animation | keep it (E16 waits for E15's master) | lift it: E16's props and canon are already fixed on their own | — |
| D5 | 5.10 Don's "palm on the edge" reads as a fist | fix it in the hand pass | leave it | — |
