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
| 27 Dec | script page | v2 | new opening, his pick A: the cannon in Don's face; it looked like E05 before | Tomas | 2 of 2 |
| 27 Dec | props sheet | v1 | `e07_props_v1.py` | "proceed" 14:34, then A | 1 of 2, waits for S2 |
| 27 Dec | props sheet | v2 | outside audit (8/10): cannon, body, paper taken; the bang stays at 0.5 s; the plant stays (locked set) | Tomas passed it on | 2 of 2, waits for S2 |
| 27 Dec | shot 1-3 | v1 | his second Gemini clip with sound (prompt v2), TV and count ours, voices and mouths; the 32 pictures and the ribbon are out | "tinka" 15:04 | motion waits for his word |
| 27 Dec | order 1 | v1 | shot 6 as one Gemini clip: start picture `e07_start_hands.py`, prompt `gemini/2_hands_prompt.txt`. Hand job: *Don holds both of Pam's hands*, no row on the hands page yet; it gets one when he approves the picture | "proceed" 15:08 | try 1 of 2 |
| 27 Dec | order 1 | v2 | Pam's pointing hand was a right hand turned round (the arms sheet's `press` cell, also in E05's tap): now a left hand, palm side to us, thumb and curled fingers seen. The same hand goes into shots 4, 5, 7, 8c | Tomas, 15:13 | |
| 27 Dec | order 1, shots 6a-6b | v1 | his clip of 15:23 passes the hands, the nod and the slip; melted pictures 63-72 and 159-167 left out; two lines, mouths, bubbles, 1,016 -> 1,017 (`e07_shot6_clip.py`, 6.4 s against 5.5 on the page) | Tomas's clip | try 1 of 2, waits for his word |
| 27 Dec | order 2 | v1 | shots 8a-8c as one clip (orders 2 and 3 together): `e07_start_end.py`, `gemini/3_end_prompt.txt`. *Changed:* she takes the mug with the hand that tapped, so her place at the screen is seen empty; her last tap is behind the lid | "proceed" 15:28 | try 1 of 2 |
| 27 Dec | order 2, shots 7-8c | v1 | his clip of 15:35 passes: she lifts, he turns the laptop, she puts it down and taps; it came 16:9, so the band is laid in our 9:16 picture and the head tops are ours; lips taken off; count to 1,702, gone when his palm comes (`e07_shot8_clip.py`, 7.7 s; it plays shot 7 as well) | Tomas's clip | waits for his word |
| 27 Dec | shots 7-8c | v1 | passed | "tinka" 15:41 | |
| 27 Dec | shots 4-5b, stills | v1 | drawn, no Gemini (`e07_mid.py`). *Proposal:* the robot stands on Don's mark and he steps in front of it after "One person."; the Client is not in shot 4 | "tinka" 15:41 | 1 of 3, waits for his word |
| 27 Dec | rough cut | v1 | the whole film joined, 26.75 s: `e07_rough.py` (cuts 0, 6.04, 12.62, 19.04); three new voices; music stops at the robot's turn; no mute test yet. Source clips in `gemini/clips/` (not committed) | "proceed" 15:44 | 1 of 5 |
| 27 Dec | mute test | v1 | 3 of 5 beats: the robot and the turned laptop are not read; "she drank" twice (`e07-mute-test-v1.md`) | "taip" 15:53 | fail |
| 27 Dec | rough cut | v2 | five fixes after the mute test, 26.25 s, `build.sh`: the robot points, the count is in its shot, the laptop turns at once with its number, a nearer last tap, shoes, one label | "Proceed" 15:57 | 2 of 5 |
| 27 Dec | mute test | v2 | 3 of 5 and one split: the robot reads as a hug, the turned laptop by one of two (`e07-mute-test-v2.md`) | | |
| 27 Dec | rough cut | v3 | the robot raises one finger; the number in Pam's glasses steps on her tap (our own close-up); one label order; no count jump; 26.96 s | "Daryk" 16:40 | 3 of 5 |
| 27 Dec | mute test | v3 | 4 of 5 and 3.5 of 5; the robot needs its line (`e07-mute-test-v3.md`) | | |
| 27 Dec | rough cut | v4 | Tomas: were the dead zone gates run? They were not. `e07_zone_gate.py`: v3 fails (the count under the buttons, 9.7-19.1 s), v4 passes; shots 5b and 6 framed a little wider | Tomas, 16:58 | 4 of 5 |

**From now on:** no cut is sent before `python3 e07_zone_gate.py <film> <mute film>` says PASS.

**Missed and now used (Tomas, 17:09):** `split/eyes-plan-v1.md` has a row for E07 (hall + glass, "Pam's finger on the laptop") and three rules shot 4 broke: watcher and watched together once; the eyeline is never a view the watcher cannot have; the office is behind her, so no front view of her from there. Shot 4 is now built from the season's own parts: `bp_set.BLINDS` raised, `INSIDE`, `eyes_test_v1.watcher`, `reaction_library_v2.close`. The window is shut in every later shot, so he lets the blinds down in this one. Stills sent, not in the film yet.
**Before any new shot:** search `REUSABLES.md`, `split/`, `reactions/` and the plan pages for the place and the job, and name the file used.

## 27 Dec, 17:18-17:36: the story, not the window

- Tomas: he watched it ten times and did not understand the plot. The window stills with Father looking at the laptop are dropped: from behind her he can see only her back and the lid (Tomas, 17:18).
- **New order (his "proceed", 17:28):** cannon, "1,000 PEOPLE!" · Pam alone makes the number · Don thanks her and asks for more, Father sees the two of them through the glass · "Who are all these people?" / "Pam." / "Move over." · the laptop goes back to her, she taps, the cannon. "One person." and "How many people?" are out.
- Stills: `e07_board_v5.py`, sheet `e07_board_v5.png`. Reused: the three clips, raised blinds and Father in the window (`in_window`), the robot's pointing arm (library D, turned to her), one wide picture for the four of them. `E07_START` sets the end clip's count (1,025 → 1,080).
- Two viewers read 4a-4b and "she is the thousand" at once. **They are not clean viewers:** the project's notes reach every agent started here. The same may be true of mute tests v1-v3. A real check needs a person.
- Both name the same fault: "You're the reason I'm successful." says Don knows, against "he thinks he is a star". And 1,081 → 999 at the loop reads as a restart. Both wait for his word. The film is not changed.

## 27 Dec, 17:37-17:55: rough cut v5, the new order

- His "daryk" (17:37): stills go into the film; Don says "A thousand people love me!"; no number in the glasses.
- **v5, 26.6 s:** 0 cannon, "999 PEOPLE" -> "1,000 PEOPLE!" · 6.0 Pam alone, two taps, "Mentioned." twice · 7.8 the hands, Father behind the pane watches them, the blinds slam · 14.4 "Who are all these people?" / "Pam." · 18.9 "Move over." · 25.7 her face, the tap, loop.
- The count runs on without jumps: 1,000 -> 1,060.
- Checked: zone gate PASS; loudness about -15.8 LUFS; every line heard right by the recogniser in the mix, except "Pam." (heard "Pamela" in the mix, "Pam" 6/6 dry) and one of three takes on Father's long "Who".
- Not checked: a person who knows nothing of the story. Agents here know the notes.

- 18:15 Tomas: "what is Pam pressing? the screen?" There was nothing on it to press. 18:16 his "yes": a red button MENTION on her screen under the fingertip, it goes in and lights at each tap; the same button lights in her glasses at the end (`e07_mid.button`). Stills `E07_mygtukas_kadrai.png`, wait for his "tinka". Still to do for the film: the hands shot's screen, the pressed state timed to every tap in all shots.

## 27 Dec, 18:22-18:40: the button in the film, v6 (27.3 s)

Outside audit of the three button stills, 6.8/10. **Taken:** a press that is felt (finger up, higher, down; the button goes in and lights, the number jumps to 115 % and settles), two rhythms, Pam's eyes to Father before the last tap, the reflection bent and half see-through, red light on her cheeks, one slow blink. **Partly:** the word under two fingers (free once she takes the mug). **Not taken:** one locked background (three scenes; he lets the blinds down at 13.6), Pam pushing or pinning his finger (he works so that she can drink; its own short, perhaps), Father acting childish (his face never moves).
- `e07_shot8_clip.py`: in the clip his finger touches 2.7 times a second (measured). Right of x 525 the band is his alone, so his hand runs on its own five-picture cycle, 4.8 a second, while she takes the mug at her own speed. The count steps on touches only: 1,005 -> 1,016.
- Last pictures: she looks at him, blinks, looks at the button, taps; it stays lit into the cannon.

- 18:35 Tomas: at 0:07 MENTION is at one place on the screen, later at another. True: in the hands shot I had pushed the button left on her screen to clear the app's buttons, and the laptop itself jumped over the cut. **v7:** Pam alone (6.0) and the hands (7.8) share one camera and one desk to the pixel, Don and Father are simply there; the hands clip is smaller (K .80) so the whole screen is left of the buttons; the button and the number stand at the same place on her screen in every shot. Gate PASS.

## 27 Dec, 18:46-19:05: v8 (24.6 s): Ruby's caption, a shorter end, a seam

- Tomas 18:46: captions as Ruby's when she speaks, the end is too long, no seamless loop. 18:49: "999 PEOPLE" stays (the end shows no number).
- Caption: Ruby TV's own `cap` (cream, red bar, Inter bold), one row at the TV's foot; the strap steps aside while she speaks and comes back.
- End 8.4 -> 5.7 s: she takes the mug at 1.56 speed, out: putting it down, the tap behind the lid, the blink.
- **The seam (`fly`):** after the tap the hall is in her glasses; the camera goes through the right one in 14 pictures and lands on the film's first picture (`first.png`, written by shot 1). The tune plays the bars before its start, the clip's own six frames of sound lead in.
- Gate PASS. `E07_kilpos_siule.mp4`: the join played through once, for looking.

- 19:06 Tomas on v8: "good". Next: the final with every check, cover, texts, then his word for commit, push and merge.

## 27 Dec, 19:06: the final and the covers

- Ruby's theme stays (his "taip"). Final `E07_The_Counter_1080.mp4` = v8, better picture quality: `E07_CRF=13`. 591 pictures, 24.6 s, gate PASS, no stretch still for longer than 0.7 s. Lines in the mix: all heard right but "Pam." (heard "Pamela"; the bubble carries it) and one of three takes of "Who are all these people?" cut short.
- Covers `cover_e07_v1.py`, `covers/`: A THEY LOVE ME! (Claude's pick), B YOU'RE WELCOME., C MOVE OVER. Wait for his pick.
- Not done: a person who knows nothing of the story.

- 19:13 review of the covers (B 8.6, A 7.8, C 5.8): B's picture with A's words. **Taken:** head and cannon bigger, the shot itself with a stream one way, a scrap on his nose, chin up (he leans back), nothing on the title, the shirt's stain off the cover. **Not taken:** nothing. `cover_e07_v2.py`, `covers/cover_e07_B_v2.png`. Texts: `e07-the-counter-release-v1.md`.

- 19:18 Tomas: cover v2 is a regression, the confetti cannot be seen. True: big stiff papers in one clump, a flash over the cannon. **v3** (`cover_e07_v3.py`): small bent flakes with air between them and gold curls, as in his clip; the black bore in view, grey smoke; his face, hair and the title stay free. **Lesson: at phone size confetti is many small separate pieces; compare the new cover with the old one at 120 px before sending.**

- 19:27 Tomas: "commit and push github". On `uptimez-s2-e07`; not merged. The rejected cover v2 is left out.

- **Not in git, needed to build:** Tomas's three Gemini clips in `gemini/clips/` (mp4 stays out): 
  cannon.mp4 `bdf34ed731c7bb75b3a4d5b9a96d66e7`
  end.mp4 `6341d1d6dc424606f68215a78a9324ad`
  hands.mp4 `9d7e12f2d3815f067a5990292e233903`
  Also left out: his 32 cannon pictures (`cannon_seq/`, 20 MB) and `e07_shot1.py`; the film does not use them.
