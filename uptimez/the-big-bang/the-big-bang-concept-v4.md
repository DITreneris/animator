# The Big Bang (E17): concept v4 — paper only

Civil War 5 of 5, the arc finale. v1–v3 are kept ([v1](the-big-bang-concept-v1.md),
[v2](the-big-bang-concept-v2.md), [v3](the-big-bang-concept-v3.md)). **v4 is a delta on v3:**
the story, the causality, the engine, the gags and the protect list all stand. What changes is
**how the film is specified**, because the repo can do things on 16 Dec that it could not on 15 Dec.

**Nothing is drawn, rendered or committed from this file.** Animation is blocked until E16 masters.

---

## 1. Why there is a v4 at all (the ledger's "why" column)

v3 spent the concept budget (3 of 3) and said the next change would be a script, not a v4. This is
not a creative re-opening — **not one story decision of Tomas's is touched.** It is a *capability*
delta: between v3 and now, the cast pose libraries, the big-men hands and the building set landed,
and the finale was still written against yesterday's constraint ("zero new hand rows, restage the
beat if a row is missing"). Specifying it against the old constraint would cost paints and
restagings we no longer need.

## 2. What changed in the repo about the job (15–16 Dec)

| # | What landed | Where | What it changes for E17 |
|---|---|---|---|
| 1 | **The cast pose library v1** — Gemini 4 × 4 sheets for Father, Don, Pam, the robot, Sofía, the Client and the guards, every cell with an id (`F-A1`…) | `DITreneris/uptimez` `docs/cast-pose-library-v1.md`; sheets in `the-blueprint/rough_work/pic_hands/<who>_gemini/library_v1/` | **A pose is now named by a cell id, not invented.** §4 below gives E17's whole film as cell ids |
| 2 | **The D sheets are painted on the rig itself** — its body, sleeves and proportions — so a D cell is the nearest thing to a cut-out; the theme sheets (A–C, E–G) are reference only, never cut out | same page, "Two kinds of sheet" | A D cell can be used almost as it is; a theme cell tells us what the hands do and then gets painted on the shot's own work frame |
| 3 | **A new pose = a new Gemini paint on that shot's work frame with the character's shared prompt**, never a vector redraw; and **a Gemini hand is cut out with the prop it touches** (a hand alone over a redrawn prop left a gap at the palm) | `docs/rules-hands-and-phones.md` rows "Mug on a finger", `sheet_hold` (insert), `sofia_hands` | The cost line stops being *canon row attempts* (four tried in ten days, two withdrawn) and becomes *paints*, which have never failed |
| 4 | **Big masculine hands as canon rows** `guard_clasp`, `client_hands`, opt-in per film (`ctm_big_hands.install()`) | rules page; `big_men_gemini/` | The Client's hands in E17 are solved before the film starts |
| 5 | **Three clean held Gemini keys cut between, no in-betweens** — Tomas's pick on the prequel's J6 and J11 after in-betweens came back "double-bent, unclean" and a body lean read "very childish" | `coming-to-the-meeting/` blocking and status | E17's two hardest acting beats (Don's reading, Pam's crossing) are built as held keys, not animated |
| 6 | **Motion on clean plates** — the hand, rag and forearm removed, the Gemini paint moved over it; one coded handle laid on each key with one reused grip hand | prequel motion tests (0.1, J1) | Any moving hand in E17 follows this, instead of a new rig animation |
| 7 | **The Client's front-walk cycle** painted on his rig (36 frames, cycle B), canon for all series | Tomas, 16 Dec | His move out of the machine's line at 0:44 is a canon walk, not new animation |
| 8 | **The building set** — facade, lobby, lift, landing, DOWNTIME café — and on the landing **Don's portrait in a gold frame**, with the decision that a **black ribbon goes on it after E17** and is removed in season 2 | `series/building-set.md`, `bld_asset_don_portrait.png`, `bld_rooms_v2_landing_*.png` | E17 has a built location one metre outside its own door, and the portrait is the series' own memorial prop |
| 9 | **Season 2 is written** and its episode 01 opens with **Don hanging his coat on his own black-ribboned portrait; it tilts** | `season-2/season-2-concept-v2.md` row 01 | E17 must leave that portrait **clean and straight** on screen, or season 2's first gag has no setup |
| 10 | **The assets-sheet pattern** ("so agents and people know what is missing") | `season-2/season-2-assets-v1.md` | E17 gets its own: [`the-big-bang-assets-v1.md`](the-big-bang-assets-v1.md) |

## 3. What the libraries make possible — **picks, not folded in**

Each of these is a cell that already exists. None is in the film until Tomas says so.

| # | Pick | The cell | Why it is worth asking |
|---|---|---|---|
| **D13** | **The robot reaches for the plug and stops.** At 0:31, when the Client points at the machine, the robot extends its gripper to the wall socket — then holds, and says "Human approval required." Don, not looking up: "I'm reading." | robot **F2**, "pulls a plug from a socket" (sheet F, sabotage and malfunction) | This is **P2 made into a picture instead of a line.** The audience sees that the machine could have been stopped by a hand that was in the room, and that the only word that would release it is the one Don is withholding. It is the causality the first coverage said was missing, readable on mute, with no new asset |
| **D14** | **Pam comes back through the smoke with the fire extinguisher.** After the blast, while nobody else moves, she is the one who acts — twice in one film | Pam **G10**, "fire extinguisher" | Her runner slot sits right there ("Some … others …", Tomas writes it). It also keeps her from standing still in the aftermath, which is where v3 leaves her |
| **D10** | **Father slips the $80 invoice into his inside pocket on screen**, during the reading | Father **A11**, "a paper into the inside pocket" | v3 left D10 open ("does the invoice show"). The cell exists, so the cause the viewer can check costs one paint |
| **D12** | **The portrait.** In the aftermath, through the office's glass door, Don's portrait on the landing: gold frame, clean, straight. **A** as the button after the empty throne · **B** not in E17 at all · **C** in E17 **and** the robot hangs the ribbon in the last beat | `bld_asset_don_portrait.png` + the landing rooms | Season 2's first gag is Don hanging his coat on the ribboned portrait. A is the cheapest plant; C spends the reveal here instead of there |
| — | **Don signs.** His last action before the blast is already a cell | Don **E1**, "signs a paper" | No pick needed: v3 has him sign. Named here so the board draws from the cell |

## 4. The film by pose-library cell

This replaces v2 §5's cost table. "D cell" = painted on the rig, near-cut-out. "Paint" = a new Gemini
paint on that shot's work frame with the character's shared prompt. "Row" = an accepted canon row in
`docs/rules-hands-and-phones.md`.

| Beat | Who | What the hands do | Source | Kind |
|---|---|---|---|---|
| 0:00 opening E | Client | mug at his mouth, head moves out of the steam | `client_hands` row + `client_gemini/` | row |
| 0:00 opening A | — | the mug walks off the nozzle; no hands in frame | prop state | — |
| 0:04 | Client | the rolled offer put down on Don's side | Client D sheet (basics) | D cell |
| 0:04 / 0:34 | Robot | presents, then the gripper at the socket (**D13**) | robot **F2** as reference → paint on the work frame | paint |
| 0:10–0:17, 0:38 | Don | the offer held and read; the check up at Father; back to the top | Don D sheet + `sheet_hold` row | D cell + row |
| 0:17–0:24 | Father | the folding chair gripped and set down farther off | Father D sheet; if it does not read at film size, **the move happens in the cut** | D cell |
| 0:21 (**D10**) | Father | the $80 invoice into the inside pocket | Father **A11** | paint |
| 0:24–0:31 | Sofía | the HR card held up, then let fall to her hip | `sofia_hands` row (2.5 / 6.8 cut-outs, already in E16) | row |
| 0:31 | Client | points at the machine | Client D sheet (point) | D cell |
| 0:44 | Client | turns, then walks out of the machine's line | walk **cycle B** (canon, 16 Dec) | cycle |
| 0:44 | Pam | one look at Don, then her shoes over the tape | insert of the shoes (E16 3.1's shape); no hands | — |
| 0:50 | Don | **signs** | Don **E1** | D-adjacent cell → paint |
| 0:54 (**D14**) | Pam | the fire extinguisher | Pam **G10** → paint | paint |
| 1:02 | Robot | still, the gripper at its side | robot D sheet | D cell |

**New canon rows needed: none.** **New Gemini paints: four** (the robot at the socket, Father's
pocket, Don's signature, Pam's extinguisher), and only two of those are in the film unless D13 and
D14 are taken.

The library page's own limits apply and are not copied into the film: no text in a cell, no real
characters, no hand over the eyes in a reaction shot, no second person in a cell.

## 5. How each beat gets built (the prequel's method)

| Beat | Build |
|---|---|
| Don's reading (0:10–0:44) | **three held keys, cut between, no in-betweens**: eyes down on the page · the check up at Father · back to the top. The prequel's J11 pick |
| Father's chair (0:17–0:24) | seated → **cut** → seated farther off, with scrape marks. The move is never animated |
| The robot at the socket (0:31) | two keys: the gripper out, the gripper held. The hold is the joke |
| Pam's crossing (0:44) | her look as one key, the shoes as an insert; the crossing itself across the cut |
| The Client's move (0:44) | walk cycle B on his rig |
| Anything with a moving painted hand | **clean plate** (hand, forearm and prop removed), the paint moved over it |

## 6. What v4 does **not** change

The governing idea (Don performs competence); the causality (one approval covers the offer and the
shutdown); the engine (everyone solves the wrong problem); the seven gags of v2 §5; Don's death and
the empty throne (v3 §1); the survivors in frame; the robot's three "Human approval required."; the
protect list P1–P8; and every rejection in v2 §5 and v3 §6 — including the policing robot, the
NORMAL label, the off-screen cough, the body, and $49,999 against $80 in one frame.

## 7. Open

| # | Item |
|---|---|
| D1 | the opening: **E** steam dodge · **A** escaping mug · **A→E** (v2 §6) |
| D4' | the loop pair: the empty sooty throne with the APPROVED page → frame 0, or the dead machine → frame 0 |
| **D13** | the robot's gripper at the socket (§3) |
| **D14** | Pam's fire extinguisher after the blast (§3) |
| **D10** | Father pockets the $80 on screen (§3) — the cell exists |
| **D12** | the portrait: **A** button only · **B** not in E17 · **C** the ribbon hung inside E17 |
| D11 | the blast's register (soot, nothing graphic; an absence, never a body) |
| — | Pam's "Some … others …" line — Tomas writes it |

Next after the picks: **S1**, then script v1 generated from `src/bb_scenes.py`, with the hand-jobs
table taken from §4 as it stands.

---

## 8. Priedas (16 Dec): the tape, and Don's mark at the machine

Tomas, 16 Dec: Don must stand closest to the machine, because it kills him. His mark is **(780,
FRONT)** — between the desk and his own door, the machine (800) at his shoulder. Nobody can stand
nearer: Pam is behind the desk (694, BACK), the Client at 640.

That puts Don **across his own tape line** (the tape runs at x 603; the floor reads "DON ←", so his
side is the left). Tomas's pick for how it happens: **Don tears up that stretch of tape himself, to
be seen doing it by Father** — a CEO does not need lines. He does it for the look, not for peace.

**Only that stretch goes.** The line keeps its run and gains a gap; the rest still burns away in the
blast, so row 17's end image ("the tape is burnt away, no sides left") survives, and Pam still has a
line to cross for the Client (P4).

So the finale's deaths are his own twice over: he dies on the far side of a line he drew, in the gap
he tore open himself, holding the approval that would have stopped the machine.

**What this changes:**

| # | Change |
|---|---|
| 1 | §4's line "the Client puts the offer down on Don's side and does not cross" is replaced: Don opens the gap himself before the reading |
| 2 | New prop state: the tape with a torn gap (its own sheet, 10 Dec rule). Plus the wad of torn tape in Don's hand — where it ends up is open |
| 3 | One hand job: Don peeling the tape. Don's D sheet or one Gemini paint on that shot's work frame |
| 4 | D1 (the 0:01 joke) is affected: this beat is a candidate for it, see below |
| 5 | P4 unchanged; row 17 unchanged; the burnt-tape ending unchanged |

---

## 9. Priedas (16 Dec): the terrace frames the film

Tomas, 16 Dec: *"00:01 turi sutapti su pabaiga. Gal reiketu pradeti nuo terasos vaizdo, kur baigiasi
tevo zodziais rest in peace, o pradzia Client kalba su tevu ir sako I will kill him?"*

The film now **opens and closes on the roof terrace**, with Father and the Client alone. Everything
else — the room, the tape, the machine, the blast, the aftermath — sits between those two terrace
beats. His picks: **the terrace frames the film** (not only opens it), and the 0:01 action is
**both, one after the other**.

### 9.1 The frame

| | |
|---|---|
| Frame 0 | the terrace. The Client's fist closes on a paper coffee cup |
| 0:02–0:03 | Father answers: he takes the unpaid **$80** coffee-machine repair invoice from his inside pocket, crumples it, lets it go over the parapet |
| then | the Client's line — the cut lands **before** it, so the seam is there |
| last frame | the terrace again, same camera, same two men. Father: *"Rest in peace."* |

Two physical actions inside three seconds, before a word: the Client's anger first, Father's answer
second. **The answer is the cause.** The $80 that is never paid is what leaves the machine unserviced
and kills Don, and the film puts it in the viewer's eye in the first seconds, where it cannot be
read as a cause until the end. That satisfies the 0:01 rule (first joke physical, readable on mute)
with a terrace opening, which a two-man conversation alone would not.

### 9.2 The loop requirement this creates

The last frame must return to frame 0 (rule 1). So the closing terrace shot is **the same camera and
the same two positions** as frame 0 — not a new angle. One thing has changed between them, and it is
the only thing: Don. The seam then reads as a cycle — these two will do this again, over someone
else.

Practical consequence: the Client's hand must be back in the frame-0 state at the end (a fresh cup,
or the same fist unclenched on the parapet). This is a staging constraint, not a choice.

### 9.3 The line must stay deniable

STORYLINE's *decided* list says the catastrophe is **not anyone's plan**. The terrace scene is
allowed to make the viewer suspect one — that is the same device as the prequel's bodyguard check,
which is written in as the sanctioned false lead. But **"better plan your explosion"** is not a false
lead, it is a confession: after it the film is a murder, and the whole engine ("everyone solves the
wrong problem") collapses into intent.

Rule for this scene: **Father's reply is dry, procedural and about money.** It must be readable twice
— as a brush-off on the way in, as an admission on the way out — and never resolve to either.

**D16 closed, 16 Dec (Tomas):**

> CLIENT: *I will kill him.*
> FATHER *(not looking at him, over the released paper)*: **He never pays for anything.**

One sentence carrying both the cause and the epitaph. Going in it is a man answering a death threat
with his own ledger — he is not listening. Coming out it is the reason the machine was never
serviced (the $80) **and** a verdict on Don's whole saga: he never paid for anything he did, until
this. Father stays fully deniable — he said nothing about the machine, the blast or the timing, only
about money. The line never resolves to brush-off or admission, which is the register the scene
needs.

Delivery: Father does not look at the Client. The line lands over the invoice as it goes over the
parapet, not before it — the paper is the subject, and the sentence lets the viewer mis-assign it.

Rejected with it: *"Do it after he signs."* — it reads twice beautifully (Don dies holding the
signature), but it sanctions the killing. Father becomes an accomplice and the engine ("everyone
solves the wrong problem") collapses into intent. *"Better plan your explosion"* is rejected for the
same reason.

Left open: **D18** is **not** closed by this. The line that would have fixed it on its own — *"Then
you'll own two companies."*, which rereads the Client's threat as acquisition rather than murder — is
not the pick, so the season-2 reading still has to be settled in its own right (§9.6).

### 9.4 What this supersedes

| # | Was | Now |
|---|---|---|
| D1 | the opening in the room: E steam dodge · A escaping mug · A→E | **closed by supersession** — the opening is the terrace. The room's first beat moves behind it |
| D4' | the loop pair: empty sooty throne → frame 0, or dead machine → frame 0 | **superseded** — the loop pair is terrace → terrace. The four absence marks (throne, shoes, portrait, APPROVED page) now sit in the **middle** of the film, not at its end |
| D10 | Father pockets the $80 on screen | **answered** — the $80 is not pocketed, it is dropped off a roof at 0:03. The cell that exists is still the right paint |
| §8 item 4 | Don peeling the tape as a 0:01 candidate | no longer needed for 0:01; it stays where it is, before the reading |

### 9.5 Cost

This is the largest cost increase proposed for E17. Until now the film reused E16's room entirely.

| Item | State |
|---|---|
| Terrace set | one Gemini base image only — **no set page, no cameras, no marks**. Needs `the-blueprint/` treatment before anything is drawn (D17) |
| Cast on the terrace | Father and the Client staged outdoors: 2 new setups |
| Hands | the crushed cup (Client), the invoice taken / crumpled / released (Father) — 3 hand jobs, Gemini paints on the terrace work frames |
| Props | paper coffee cup; the $80 invoice as a loose sheet (its own prop sheet) |

### 9.6 Consequence to settle

Season 2 jails the Client **for signatures**, and that is its joke. If E17 has him say *"I will kill
him"* three seconds before Don dies, the audience may read the arrest as being for the murder, and
S2's own punchline goes with it. Either the line changes, or S2's first episode has to say out loud
what he went down for.

### 9.7 New open items

| # | Item |
|---|---|
| ~~D16~~ | **closed 16 Dec** — *"He never pays for anything."* (§9.3) |
| **D17** | the terrace set page + cameras, before any drawing |
| **D18** | the Client's line: *"I will kill him"* verbatim, or something that cannot be read as a murder plan (§9.6) |
