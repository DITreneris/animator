# UptimeZ Inc.: production process v2 (29 Nov; approved for Office Noir 5 on)

[`production-process.md`](production-process.md) (v1, 22 Nov) stays as it is and governs the films already in progress. v2 keeps v1's four rules (one source, checks that fail the build, five stops, a version budget) and adds what the repo has learned since: episodes 13–16, Office Noir 2–5, the canon repo (DITreneris/uptimez), lessons 123–252. The first film to follow it would be Office Noir 5.

## 1. What the repo shows

### 1.1 The budgets were written and not kept

Highest version number of each kind of file on `main` (a count of file names, not of hours):

| Film | Script | Board | Rough / film | Cold tests | Motion tests | v1 budget |
|---|---|---|---|---|---|---|
| First Search (before v1) | 10 | 33 | 35 | | | |
| Office Noir 2 | 7 | 8 | 42 (release) | 41 | 28 | script 4, film 5, motion 3 |
| Office Noir 3 | **73** | 2 | 38 (film) | | | script 4 |
| Office Noir 4 | 16 (generated) | 9 | 25 | 13 | 2 | film 5 |
| The Offer (first under v1) | 6 | 2 | **61** | **52** | | film 5 |
| One Star | 18 | 7 | 28 | | 8 | |

v1 says: "when a stage runs out of budget, the next version needs a written reason, or the work goes back one stage." Nothing counts the versions, so nothing stops.

### 1.2 What worked, and stays

| Practice | Where it proved itself |
|---|---|
| One scene file generates script, board and film | Noir 4: 16 script versions cost nothing, they were generated. Noir 3 wrote 73 by hand |
| A check counts only after it fails a planted fault | `uz_check_validate`, `speech_gate.selftest`, `phone_gate`, `rv_hands` FUNC |
| Stills as PNG before any render; a 540 preview before 1080 | every film since Noir 2 |
| Decisions as multiple choice (/grill-me), then build exactly what was picked | Noir 5 concept v1–v3 and script v1–v4 in one day |
| Outside reviews as a table, "what correlates", at most two rounds | Noir 3 lines proposal, Noir 4 ending, Noir 5 coverage |
| A lessons sheet with line numbers before code | Noir 4 speech, Noir 4 cold fixes |
| Opt-in flags, md5 of approved renders, freeze of approved films | Noir 4 v23 byte-identical with the mug flags off |
| Canon as pointers: sets, characters, props table, hand job table | lesson 251, CANON.md |
| Every hand listed before any is drawn | episode 15, Noir 5 hand jobs v1 |
| Mute-test questions written into the script | Noir 3 script v1 |

### 1.3 What v1 does not cover

| Gap | Evidence | Cost |
|---|---|---|
| **Funny is tested last.** The cold mute test proves the film reads, not that it lands | Noir 4: every mute test passed 3/3; real viewers "did not understand the joke and irony at the end"; the ending was rebuilt at film v23–v25 | a new ending after the master was nearly done |
| **No concept stage.** v1 starts at the script | Noir 5 changed whose dream it is twice before a script existed; that was cheap because it was a concept | none, if kept as a stage |
| **No gag and pace audit of the script** | Noir 4's middle sagged (20–52 s) and was trimmed at v25; Noir 5 script v1 had two body gags in 48 s indoors | found on paper in Noir 5, on film in Noir 4 |
| **"The previous episode as built" is a step that gets skipped** | lesson 251: episode 16 drew a retired price tag for seven acts | a prop redrawn in every frame |
| **Hands are patched, not planned** | lessons 247–250: four rounds on "pasted" hands before asking which function drew them | The Offer's 52 cold tests |
| **A full render per fix** | Noir 4: about 13 minutes each, three in one evening; Tomas: "why so long?" | waiting |
| **Two repos** | the canon repo's STORYLINE is v3.4, animator's v3.5 | a wrong canon read |
| **Know what the film is before fixing it** | lesson 252: a size fix removed the spin the film was about | three versions back |

### 1.4 Three causes behind most of it

1. **Nothing enforces the budget or the order.** Stops and budgets are prose; a gate that is not code gets skipped under a deadline.
2. **Comedy is checked by reading tests.** Agents shown frames can say what happens; only people with sound can say whether it is funny.
3. **Fixes go to the symptom.** The hand is moved before its job is named; the prop is drawn before the last film is opened; the film is re-rendered before the fix list is full.

## 2. What v2 adds to v1's four rules

### Rule 5. A ledger per episode

`<episode>/<ep>-ledger.md`, one row per version of anything: date, stage, version, what changed (one line), who asked, the gate results, and the count against the budget. The build script appends the row. **A version over budget cannot be built without a row that says why**, written before the build. At a stop, Tomas gets the ledger's last rows, not a new summary.

### Rule 6. Funny is tested before animation, by people, with sound

After the voices exist, a **talking board**: the board's key frames cut to the real takes, with the effects that carry a joke (about a day's work, no animation). Tomas shows it to two or three people who know nothing and asks one question per film ("what's funny at the end?"). This is a new stop. A film that reads and does not land goes back to the script, not forward to animation.

### Rule 7. Paper audits before drawing

Three tables are written from the script and sent together with it:

- **the gag map:** every joke, physical or idea, with its time; no stretch over about 6 s without a physical one; every prop that is set up is used again;
- **the canon check:** the script against STORYLINE, the cast rules, the props table and the set pages, with the previous film opened **as built** (its last stills), and both repos' versions named;
- **the hand jobs:** every hand of every shot with its row; pending rows named.

### Rule 8. Fixes in batches, renders in pieces

- A fix is first seen in a still, then in a **segment render** of its shots (`film_seg`, as Noir 4's `on4_text.py seg A B`), then in the full film.
- A full render is made when the fix list is closed or Tomas asks, not after each fix.
- Before any fix, one line: what the shot is for (its job in the film). A fix that removes that job is refused (lesson 252).

### Rule 9. Canon first, in a fixed order

Before stage 1 and again before stage 4: STORYLINE (animator; say if the canon repo differs) → CANON.md → the set page → the props table → the hands page → the last film as built → `docs/lessons.md` for the topic. New canon (a prop, a set, a hand row) is written on its page before an episode draws it; the hands page changes only when Tomas says.

## 3. The stages (v2)

New or changed against v1 in **bold**.

| # | Stage | Out | Pass | Budget | Stop |
|---|---|---|---|---|---|
| 0 | Start | branch, folder, **ledger**; **canon read in rule 9's order, the last film opened as built** | the branch it builds on is on main or named; **a canon note in the folder** | | |
| **0.5** | **Concept** | `<ep>-concept-vN.md`: the governing idea, whose want against whose, the 0:01 physical joke, the one image, the ending, the protect list; decisions by /grill-me; one outside coverage, triaged | **G0, G1**; the ending is an image, not a text to read | 3 | **1** |
| 1 | Script | hand-written script from the best template (Noir 3 v1 + Noir 4's "action → reaction"): picks table, protect list, staging rules, shot tables with times, count, first cuts, holds, reuse table, canon, mute questions, voices. **With it: the gag map, the canon check, the hand jobs (rule 7)** | G0, G1, **a line budget (Noir 2's 11 lines in 64 s is the mark; over 20 needs a reason)**, every turn an action, **no gap over 6 s without a physical joke**, G6 on reviews | 4 | **2** |
| 2 | Voices | auditions, takes, timing JSON; phoneme check before recording | every dry take heard word for word; the real length known | | **3** |
| **2.5** | **Talking board** | sketch-level key frames cut to the takes, with the joke-carrying sounds | **two or three real people, sound on, one question (rule 6)**; two cold agents on the frames for reading | 2 | **4** |
| 3 | Look and set | cast sheets at series proportions; **a set page per new place**; **the props table filled in**; lessons sheets | earlier work md5-identical; **silhouette tests for pending hand rows** | 3 per sheet | |
| 4 | Scene file and layouts | `src/<ep>_scenes.py`; generated script, layouts, shot plan, blocking sheet | G2; `uz_check`; **`set_gate`, the hand gate reading the hand-jobs table, the prop gate** | 3 | **5** |
| 5 | Board | one key frame per shot, generated | G3; G4 on the whole board with the loop question; **the hardest beat tested alone first** | 3 | |
| 6 | Motion tests | the hard moments | G4 on 8 fps strips | 3 each | |
| 7 | Animation | scene renders | all gates on every drawing; before/after strips | | |
| 8 | Rough cut | the film with sound, 540 | G5 in full; G4 with words on; **the same people as stage 2.5 if possible** | | **6** |
| 9 | Polish | numbered fix lists, **segment renders (rule 8)** | each fix seen in the render; every instance checked | 5 | |
| 10 | Reviews | triage tables | G6: two rounds | 2 | |
| 11 | Master and cover | 1080 master, cover | G5 on the final file; ffprobe; PSNR against the 540; cover at 120 px | | **7** |
| 12 | Close | film doc as built, lessons, README / INDEX / STORYLINE rows, **CANON.md rows for new props and sets**, a git tag | a pull request per episode when Tomas asks | | |

**Order note (29 Nov, first use on Office Noir 5):** stage 3 splits. **3a, the sheets for new character looks, comes before the talking board** (lesson 86: a new look goes on a sheet before it goes into any film or animatic); 3b, sets and props, comes after it. The board uses real rigs; only its sets are sketch-level.

Seven stops instead of five: the concept and the talking board are the two added. Both are cheap to change at; every stop after them costs a render.

## 4. What every stop sends

1. The file, and one line on what changed.
2. The gates with evidence (numbers, a frame, a file), and what was **not** checked.
3. The ledger's rows since the last stop, with the budget count.
4. Open decisions as multiple choice, recommended first.
5. Risks seen on rereading.

## 5. Office Noir 5 under v2

| Stage | State on 29 Nov |
|---|---|
| 0 Start | branch `uptimez-office-noir-5-v2`; no ledger yet; canon read (both repos) |
| 0.5 Concept | done: concept v3 (3 of 3) |
| 1 Script | script v4, **4 of 4: the budget is spent**; gag map (the audit of v1), canon check (in v4), hand jobs v1 written. Waiting for Tomas: stop 2 |
| 2 Voices | next: phoneme check of the 9 lines; Sofía's narration audition (low, cool); takes; timing |
| 2.5 Talking board | sketch frames for 34 shots cut to the takes; Tomas shows it to two or three people: "what's funny at the end?" |
| 3 Look and set | cast sheets (Mom as agent and granny, Santa Don, the cop with the beard, the guards); set pages (garages, square, cloakroom door, the club); lessons sheets (sets, speech); silhouette tests (`knit`, `trumpet`, `hush`) |
| 4–12 | as the table above; the interrogation (6.1–6.7) is the hardest beat and is tested alone first |

First three actions if this is approved: start the ledger with today's rows; the phoneme check and the narration audition; the lessons sheets.

## 6. Decided by Tomas (29 Nov, /grill-me)

- **The talking board is a fixed stop** for every film: people, sound on, before animation.
- **The ledger blocks:** a version over budget is not built until its row says why.
- **v2 applies from Office Noir 5 on.** Episodes in progress (15, 16) finish under v1 (the freeze rule).
