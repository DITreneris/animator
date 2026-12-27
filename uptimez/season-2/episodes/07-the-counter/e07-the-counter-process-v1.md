# E07 *The Counter*: working process v1 (27 Dec 2026)

Tomas picked E07 as the next film (27 Dec) and asked for its process in detail. Paper only; nothing is drawn.
Story, beats and the seven lines: [`e07-the-counter-concept-v3.md`](e07-the-counter-concept-v3.md) (closed 22 Dec). General stages: [`../../FILM-PROCESS.md`](../../FILM-PROCESS.md). This page says what is different here, in what order, and where the work stops. *Proposal* = not his pick.

**The film in one line:** a thousand mentions are one woman's finger; Don thanks her and asks for ten thousand, Father joins in, and she loses her coffee again.

## 1. Picked (Tomas, 27 Dec, 13:37): 1A, 2B

The script page is [`e07-the-counter-script-v1.md`](e07-the-counter-script-v1.md). **It wins over §2, §3 and §5 here**: E05 as built changed the tap (the screen's edge, not the trackpad), the desk's layout and the orders (four, not six).

| # | Question | A | B | What the repo says |
|---|---|---|---|---|
| 1 | Father sees Sofía's spoon flick. He moved it here from E04 (23 Dec); it has no beat | **its own insert, about 8 s,** right after E07 | inside E07 after beat 4, Father is already at the glass; about 31 s | E05 had the same case: the recording inside it was called "a different story" by all three viewers and became its own film (E05 process §7). Two secrets never share a look (D90) |
| 2 | "One." A one-word line passes too fast (his rule, 24 Dec); the line was closed on 22 Dec | "One." with a full second of silence after it | "One person." | the reveal is held 0.6 s or more (L136), music stops under it (L390) |

Everything below is written for 1A.

## 2. The shots (13, 26 s, mean 2.0 s)

| # | s | Picture | Line | What moves, and how |
|---|---|---|---|---|
| 1 | 0-1.4 | hall, a little high: Pam, mug at her lips, finger on the trackpad, **999**. Tap 0.4, **1,000** 0.45, the cannon 0.5, dots in the mug by 0.95 | laptop "Mentioned." | code: finger, digits, cannon, dots; Pam blinks once |
| 1b | 1.4-2.5 | from above: dots float in the coffee; her finger taps on, 1,001 | | code |
| 2 | 2.5-4.5 | the hall TV, Ruby LIVE; Don stops in mid-step under it | caption "One thousand mentions!" | Ruby's talk clip on the TV; Don: walk pose to stop |
| 3 | 4.5-6.5 | Don, palm on his chest; Pam taps behind him | "You're welcome." | two poses, lips, face change |
| 4 | 6.5-8 | through the glass: Father looks at Pam's finger, the Client at his TV | | eyes only |
| 5a | 8-9.6 | Father caught in mid-step, stops at her desk | "How many people?" | two or three walk poses, lips |
| 5b | 9.6-12.5 | the robot; its whole body turns to Pam; push in | "One." | robot's turn, code; silence |
| 6a | 12.5-15.4 | Don takes both her hands | "You're the reason I'm successful." | **clip 1** |
| 6b | 15.4-18 | she nods; one hand slips out, back to the trackpad | "Can you do ten thousand?" | the end of clip 1 or a second picture |
| 7 | 18-21 | insert: two fingers, two sleeves, digits run | | code on a Gemini picture; push in |
| 8a | 21-23.4 | Father taps faster; Pam lifts the mug, nobody stops her | | **clip 2** or three poses |
| 8b | 23.4-25.4 | his eyes go to the empty trackpad; he slides the laptop to her, lid to us; she lowers the mug | | **clip 3** |
| 8c | 25.4-26 | close: her fingertip on the trackpad, tap → frame 0 | | code |

**Protected, never cut:** 1, 5a-5b, 6a, 6b, 7. **Cut first:** 3.
**The count never goes back on screen:** the last digits seen are in 7; 8b shows the lid, 8c no digits (L257).

## 3. What we have, what is missing

| Need | Have (checked) | Missing |
|---|---|---|
| Rooms | hall D `split/split_s2_v1.py`; office V1 `split/office_s2_v2.py`; the look through the glass `reactions/reaction_library_v2.py` | nothing |
| Pam | arms `mug`, `press`, `type` in `characters/gemini_arms_s2.py`; her desk shots in `05-mentioned/e05_rough_v1.py` | her lips at the mug; her hands held |
| Don | faces 45, 47, 75-80 (canon `don-faces-library-v2.md`); `palm`, `heart`, `down` arms | holding both her hands. The Pam-Don sheet has only a one-hand handshake (bottom right) |
| Father | walk W, basics A, press D (canon `father_gemini/library_v1`); talking mouths on `uptimez-s2-act-1`, `gemini-orders/father-faces/` | finger on the trackpad; palm on the lid; eye directions |
| Robot | rig, `blink6` in `e05_rough_v1.py` | nothing; the turn is ours |
| Laptop | `laptop()` in `05-mentioned/e05_stills_v1.py` | states 999, 1,000, running; the back of the lid |
| Cannon, confetti, mug | `../src/set_ob_v6.py` `cannon`, `confetti`; the mustard mug | the cable; dots on the coffee |
| Ruby on the TV | `runway/reusable/ruby-talk/`; the TV look `05-mentioned/e05_tv_v1.py` | the line |
| Voices | every voice is picked: laptop `af_nicole`, Father B, robot B, Don, Ruby C | seven takes |

## 4. The stages

**Stop** = nothing goes on before his word. A failed gate goes back one stage. Budget: how many versions before a written reason is needed.

| Stage | Work | He sees | Passes when | Budget | Stop |
|---|---|---|---|---|---|
| **0 Start** | branch `uptimez-s2-e07` from main. From `uptimez-s2-act-1` take by path only Father's mouths and the D94 note (a new number: main's D94 is another decision). E05 opened as built: her desk, camera, laptop | nothing | the E05 desk shot redraws the same from this branch | | |
| **1 Script page** | the table above with picks 1-2; hand list; mute questions; ledger page | one page | the lines read aloud as one text; every hand has a row or an order | 2 | **S1** |
| **2 Props** | one sheet: laptop 999 / 1,000 / running / lid; dots in the mug from above and level; the cable | the sheet with silhouettes, full size and 270 px | 999 and 1,000 read at 270; the dots read as paper, not milk | 2 | **S2** |
| **3 Work frames and orders** | our frame first, hands drawn in it, no badges; then one order at a time (§5) | each frame before he spends a generation; an OK / partial / fail audit of what came back | anatomy right in our frame already; in the result: hands, sleeves, faces, the same room | 2 tries a picture, then the fallback | **S3**, each order |
| **4 Board** | 13 stills from finished pictures | one sheet at 270 px and the stills at full size | speech gate, zone gate, heads in proportion, nothing cut (work order 4) | 3 | **S4** |
| **5 Voices and talking board** | seven takes; stills cut to them with the tick, the pop and the silence | takes, then a 26 s talking board | the silence after "One." works by ear; two or three people say who made the number | 2 | **S5** |
| **6 Motion tests at 540** | T1 shots 1-1b · T2 shots 6a-6b · T3 shots 8a-8c joined to 1, played twice | three short clips | §6 | 3 each | **S6** |
| **7 Rough cut at 540** | the whole film with sound; then the mute test | the film and the test table | 4 of 5 beats; motion gate; no swaying | 5 with stage 8 | **S7** |
| **8 Polish** | his list + one outside review, all in one batch | changed stills only, then one render | every point done or said not done | with 7 | his "render" |
| **9 Final 1080** | render, zones on every frame, loop, loudness, each line recognised | the file, and what was not checked | all gates | | **S8** |
| **10 Cover and texts** | three covers, then the picked one better; title, description, comment | sheets | the words are in the film; no `#shorts` | 2 outside reviews | **S9** |
| **11 Close** | lessons, reusables, ledger S2, E07's row in the sheet and README; commit, push, merge | the list | a clean checkout builds the film | | his "commit", "push", "suliek" |

Commit to the branch from stage 1 on and push when he says so: E03 and E04 still live only on one machine.

## 5. The orders, riskiest first

One order, one pose, at most two attachments, the frame with hands already drawn. Prompt in plain words, no "first image".

| # | Picture | Attach | Fallback after two failed tries |
|---|---|---|---|
| 1 | Don holds both of Pam's hands over her desk, both waist up | our frame + the Pam-Don sheet | the one-hand handshake we already have; if that fails too, palm on his chest, no touch (concept v2) |
| 2 | Father's palm on the lid's edge, the laptop halfway to her, her mug raised | our frame + Father A | he pushes it with one finger (order 3's hand) |
| 3 | Father leaning in, one finger on the trackpad beside hers | our frame + Father D | press D's arm cut out and laid in the insert only |
| 4 | Pam, the mug at her lips by its handle, three-quarter | our frame + Pam D | the `mug` arm we have, the lift cut before the rim |
| 5 | Father's head, 12 cells: eyes left, right, down, away; lids lower; blink | `father_head_neutral.png` alone | code pupils as in `reaction_library_v2.py` |
| 6 | the insert: two hands on one trackpad, purple sleeve and Father's | our frame + result 3 | 3's hand and Pam's `press` laid together |
| 7 | only with 1B: Sofía with cup and spoon | our frame + her S2 hands sheet | `13_W3_spoon.txt` on act-1, already written |

**Clips.** Three at most: 6a, 8a, 8b. He makes them from the approved picture as its first frame. Everything that must exist is in that frame (glasses appeared from nowhere on the terrace); the prompt says "one action, once, then hold still". We take only the clean frames and list the bad ones. If a clip fails twice: in-between poses, cut in mid-action.

## 6. The tests

| Test | Open question first, then | Pass | If not |
|---|---|---|---|
| T1 0:01 | What landed in her cup, and why? | confetti, from her tap | bigger dots; 1b longer |
| T2 hands | What does he want from her? | he is thankful, then asks for more | the fallback of order 1 |
| T3 ending | What did she want, what stopped her? Did anything jump? | coffee, the work; no jump; nobody says "cruel" | the lift lower; concept's 8-alt |
| Whole film, no sound | Who made the number? Who knows it at the end? Who do you feel sorry for? What happens next? | she alone; both men; Pam; more tapping | the beat goes back to stage 4 |

Agents who have read this project are a weak test: at S5 and S7 one or two real people are worth more.

## 7. What can go wrong

| Risk | Sign | Answer |
|---|---|---|
| Four things in the first second (tap, number, cannon, dots) | T1 | the number changes on the tap; nothing else in the frame moves |
| It repeats E05 (her desk, her mug, a spoiled coffee) | viewers call it the same film | wanted as escalation (D88): other angle, she is the cause herself |
| Father reads as scolding her | T3 | his face still, his look on the trackpad, never on her |
| The robot reads as accusing | T2 | a slower turn, no push past its face |
| Text in zones: the count sits low on the desk | zone gate | camera so that the laptop stays above y 1440 and left of x 940 |
| The Client learns it | board | after shot 4 he is in no frame |

## 8. Ledger

| Date | Stage | Version | Change | Asked by | Budget |
|---|---|---|---|---|---|
| 22 Dec | concept | v3 | closed | Tomas | 3 of 3 |
| 27 Dec | process | v1 | this page | Tomas | |
| 27 Dec | script page | v1 | picks 1A, 2B; checked against E05 as built | Tomas | 1 of 2 |
