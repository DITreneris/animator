# E01 *Breaking*: the lessons that apply (v1, 21 Dec 2026)

CLAUDE.md step 1, before any stage 3 code. Collected from `docs/lessons.md` (numbers as written there; `L` = the file's line where a lesson has no number) and Tomas's standing rules. Hands, bubbles and legs are not here: those go by their rules pages (HANDS.md, `docs/rules-bubbles.md`, `docs/rules-legs.md`), a named row before every drawing.

## 1. Props and states (stage 3)

| # | Rule | E01 use |
|---|---|---|
| Tomas, 10 Dec | A new prop, or a known prop in a new state, gets its own sheet first (the thing, its black silhouette, in the shot at full size and 270 px), and goes in only after his yes | foam states, portrait + tag, BREAKING block, nameplate, remote, call camera, break-up blocks, robot heart, Ruby's real smile |
| Tomas, 9 Dec | Never invent a prop, room, size or hold: look it up in the canon first (uptimez CANON.md, sheets) | the mug, the TV, the remote (P4's own), the office set V1 |
| 104, 110 | One prop, one drawing, one place across the series | the remote and the nameplate are the same drawing in every shot; the TV picture is one source |
| 160 | Two things that share one drawing share every change: a prop in two states gets two sources | the call feed (whole) and the cropped call (9c) |
| 59 | Props carry one job and read at a glance | DECEASED, the remote |
| 117, 146 | Something that changes must change on screen | the foam slides off in steps; the tag flips MISSING → DECEASED on camera |
| 183 | A loop is a state: every object the film changes is changed back on screen | the foam is gone before the mug comes up (beat 10) |

## 2. Signs, screens and text

| # | Rule | E01 use |
|---|---|---|
| 25, 111 | Signs read at 270 px; a word that carries a beat is big | DECEASED, BREAKING, the strap, LIVE CALL |
| 80 | Fit text by measuring it | the strap and the tag in their boxes |
| 118 | One text at a time on a screen | the studio screen: the portrait tag alone, then the call |
| 8 | Never show the punchline's words before the reveal | DECEASED appears in beat 5, not on the beat 2 ticker |
| 33, 79, 170; Tomas | Narration and cards at the top; the bottom quarter is the app's | the strap and ticker stay above y 720 (540 px) |
| 124–126 | Faces and story props out of the dead zones, measured where the rig drew them; the board looked at under the app mock | the remote, the nameplate, Don's wave, the portrait |
| 216 | A bubble's clash list holds signs and story props | every line's `avoid` |

## 3. Staging and acting

| # | Rule | E01 use |
|---|---|---|
| 22 | One idea at a time: one thing moves, the rest wait | beat 6 in R3's order |
| 20, 101 | A turn is an action, not a glance | Father's head turn is a held turn (0.6 s), Don's glance at Father goes with a nod |
| 21, 23, 136, 187 | Every reaction is a take with a hold; the turn gets the time; never cut on the joke's own frame | Pam's freeze, Ruby's hold on Don before "tighter" |
| 53 | Reactions face their target | Sofía faces the TV, the robot faces Sofía, Father the TV |
| 128 | Calm is heavy lids, level brows, a flat mouth | the Client, Father |
| 131 | A still cannot carry motion: motion tests | the four hard moments (production plan §4) |
| 191 | Two threads read as two cartoons until one prop names the join | the TV picture (Ruby on the office TV and the hall TV; the office on Ruby's screen) |
| 255–259 | Two spaces: show the other space at every place change; J/L-cuts; pair lines across the link | studio ⇄ office: the call; Ruby's "Is everything under control?" answered by the Client's "Now." |
| Tomas, 17 Dec | Characters big for a phone; no quarter crowded and the rest empty | every board frame checked by me before sending |
| Tomas, 27 Nov | A shot too complex to draw well is simplified | beat 6: R3's hierarchy, fewer movers |

## 4. Motion, mouths, the loop

| # | Rule | E01 use |
|---|---|---|
| L1579–1580 (285) | A board of stills cannot approve motion; run `tools/motion_gate.py` and `loop_gate.py` on every render | after the board, the motion tests |
| L1582 (285) | A speaking face with a still mouth is a fault; the repo's lip sync (`iwry_mouths.py`, `tg_visemes.py`; Ruby: `ruby_tv_voices` visemes) | every speaker; Ruby's mouths from *HERO SAVES TWO* |
| 57, 74 | Frame 0 drawn by the same code as the last frame; a loop ends on frame 0's exact shot | frame 0 = P5's frame 0 PNG; beat 10 ends on it |
| 112 | Hold frame 0 before anything moves (≥ 0.4 s) | P5's first 0.4 s |
| 113 | The sound must not stop dead at the seam (fade ≤ 0.3 s) | the steam hiss runs through |
| 143 | A loop of actions checks the set, not only the frame | the foam state, the mug, Pam's hand |

## 5. Runway footage

| # | Rule | E01 use |
|---|---|---|
| 301 | At most two files per request; paste the prompt; Tomas downloads takes; Gemini never without hands; measure reach | no new take planned; any spend needs his yes with the price |
| Runway pack rule 3 | Runway does organic motion only; holds, reflexes, steam, zooms are code | the bow, the lean, the head turn, the zoom, the steam |
| 180 | Check the delivered file, not the frames you meant to put in it | the P4 and P5 cuts inside the final encode |
| 303 | Live = caption inside the broadcast picture; video = bubbles with a tail (`below` under the face where there is no wall); the gate is fed the Client's head and the measured chin | every line of rough v4 |

## 6. Work rules (Tomas, standing)

- Show the still (.png) before any video; send and wait; commit only after "tinka".
- Do only what he named; write "Keičiu: X. Visa kita lieka." before a change; report other faults, don't fix them.
- A gate fault is a stop: never send a still that a gate fails.
- Decisions on how to fix rest on the canon and the lessons, named; not on my own recommendation.
- Two failed tries at one spot: stop and give him options with pictures.
- Every agreed fix stays on one open list until done.
