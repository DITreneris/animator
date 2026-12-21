# My AI Made Me Rich: audit of the v4 base and the process for the film

13 Dec 2026. Audited: `hoodyz/made-me-rich/` on `main` at `80b2851` (PR #229, `made-me-rich-v4`), against `hoodyz/CLAUDE.md`, the `animation-episode-gates` skill, `docs/lessons.md` (289, 290), `docs/rules-motion.md` and the Comfort Zone V9 build. Nothing in the repo was changed.

## 1. What the base is

A 20 s, 600-frame, 15-shot film drawn in Node canvas (`v4/src/*.js`, about 840 lines), with its own Hoody and MY AI, synthesised music and effects, and Flite placeholder voices. Its own README says: "Snippet only. Not a series-gate pass." That is accurate. It works as a **moving storyboard**: the story, the acting sheets and the sound cues are usable; the drawing, the cast and the build are outside the series.

Story as built: Hoody says "Make me rich!" and hands the robot his $100 (1) → the graph hits $1,000,000 (3) → high five (4) → cut: he begs on church steps (5) → a passer-by drops one coin (6) → a red car arrives, MY AI in gold shades driving two women (7–8), label OUR MONEY → ITS MONEY → he lifts the cup hoping (9) → the robot takes the coin: "Reinvesting." (10–11) → drives off (12) → the coin match-cuts into a slot machine (13) → 777 (14) → he turns the cup over, deadpan (15).

## 2. Audit: OK / FAIL

Measured with `hoodyz/qa.py` and `hoodyz/motion.py` on `RICH_v4_No_Voice.mp4`; positions computed from the source (scene units × 2.4 = pixels) or read off stills at full size.

### Story and series check (G0–G2)

| # | Point | Verdict | Evidence |
|---|---|---|---|
| 1 | What Hoody wants | OK | "Make me rich!" at frame 5; the want is in the title |
| 2 | MY AI takes it | OK | the $100 (F36–77), then the last coin (F351–398) |
| 3 | Ironic surface | OK | the title against the cup; "Trust me." / "Reinvesting." |
| 4 | One iconic image | OK | gold shades lifting a coin out of a beggar's cup; the upturned cup |
| 5 | Someone who matters sees him fail | **FAIL** | the witnesses are two unnamed passengers. No Eva, no cat. The series' triangle (Eva charmed by MY AI's competence, Hoody third wheel) fits this car exactly and is unused |
| 6 | First joke by 0:01 | **FAIL** | the first second is a bubble and a piggy bank: a line, not a gag. First physical action at F36 (1.2 s); the first laugh is the church cut at 5.4 s |
| 7 | Every turn is a physical action | **FAIL** | the main turn (the million becomes ITS) happens in a cut. In shot 4 they celebrate together; in shot 5 he is a beggar. Nothing shows the robot keeping the money; the label flips only at F296, 4.5 s after he is already poor |
| 8 | A prop used at the end is there from the first wide | partial | the slot machine and the casino exist only in the last 3 s; the robot gets from the car to the casino inside a match cut |
| 9 | Concept doc, score, protect list | **FAIL** | none in the folder. The rule: score every concept on the four checks before any stills |
| 10 | Shot list with action + reaction, eyelines, speaker, prop timeline | **FAIL** | `shots.csv` holds frame numbers and titles only |
| 11 | Loop | open | frame 0 ≠ frame 599 on purpose (seam 69.6 of 255). A linear film is allowed, but it is your call and it was not put to you |

### Cast and canon

| # | Point | Verdict | Evidence |
|---|---|---|---|
| 12 | Canon Hoody | **FAIL** | redrawn in JS as a chibi (head about half the figure, no neck, stub legs). The canon is `hoody2` in `comfort-zone/cast_cz2.py` (full body, canon legs, cuffs, pocket) |
| 13 | Canon MY AI | **FAIL** | redrawn; free two-point arms instead of the fixed two-segment rig in `perfect-date/characters/myai.py`; no stepping walk |
| 14 | One size rule (MY AI = 0.6 of Hoody) | **FAIL** | frame 0: the robot's head is as big as Hoody's and they sit at one height |
| 15 | Hands | **FAIL** | own `palm`, `grip`, `pinch`, `steeringHand` shapes. Not the hands canon (DITreneris/uptimez), no hand-jobs table, no silhouette tests |
| 16 | Acting range | OK, keep | 16 Hoody expressions and 12 MY AI poses, named and on sheets: the best acting reference the series has |
| 17 | Series kit (title bar, `capsule_pop`, bubbles, `hand_at`) | **FAIL** | all redrawn. The label pill runs to x ≈ 1018 px (1024 at the pop); the text limit is 960 |

### Composition and dead zones (G3)

| # | Point | Verdict | Evidence |
|---|---|---|---|
| 18 | Nobody cut by the frame edge | **FAIL** | shot 10, the theft (F351–398): the thief is half out of the right edge at the film's key beat. Shot 11 the same |
| 19 | Text inside y 210–1600 | **FAIL** | under the pushes of shots 10, 11 and 15 the sign's "HELPS" sits at about y 1650 |
| 20 | Speech tails | partial | "REINVESTING." sits low on the car with a tail up to the robot's chest, not beside its face screen; it is on screen 0.63 s |
| 21 | Scene integrity on the street | OK, keep | the church, Hoody, cup, coin and car live in one coordinate system; the seven shots are camera windows on it. The coin, cup and fingertips share one trajectory |
| 22 | Coin match cut F461 → 462 | OK, keep | same centre and radius on both sides of the cut |
| 23 | Home handoff (shot 2) | partial | a separate drawing: new arms, a pig three times the size of shot 1's; reads as an insert, but it is not the same scene |

### Motion, sound, QA

| # | Point | Verdict | Evidence |
|---|---|---|---|
| 24 | Pace | **FAIL** | 15 shots in 20 s, mean 1.33 s; shot 13 is 0.70 s, shot 12 is 0.90 s. Your pick on Comfort Zone: no shot under 0.8 s, after "too fast, I can't follow" |
| 25 | Motion gate | **FAIL** | shot 5 (church steps, the reveal) 0.15: frozen for 1.4 s, he does not breathe. Shots 3 (0.86), 9 (0.94), 1 (1.02) are at the floor |
| 26 | `qa.py` | **FAIL** | transfer tag `iec61966-2-1` (not bt709); −16.3 LUFS (target −14 to −16). Size, rate, frame count, true peak −1.3 dBTP pass |
| 27 | Voices | **FAIL** | Flite. The series: Hoody is your recording; MY AI has a locked voice (`perfect-trip/vo/voices.py`). The speech master is not in the repo, so no line was ever tested in a mix |
| 28 | Cold mute test, continuity gate, safe-zone gate | not run | none exists for this film |
| 29 | Sound cue sheet | OK, keep | every cue sits on a frame number; engine, clinks and reels are synthesised, no licensed audio |

### Build

| # | Point | Verdict | Evidence |
|---|---|---|---|
| 30 | Engine | **FAIL** | Node canvas; the series is pycairo and episodes share kits by import. Nothing here can use them, and no gate can wrap a prop's draw call |
| 31 | One source of timing | **FAIL** | cuts are repeated in `board.py`, `previews.py`, `shots.csv` and `09_run.js`; line times in `dialogue.py`, `mix.py` and `04_home.js`; every function carries bare frame numbers (Comfort Zone V9: `timing_v9.py`) |
| 32 | Housekeeping | partial | `package.json` 3.0.0 under V4 titles; `board.py` prints the in-point as the length; `package.py` asserts two films that are not in the repo; `shots.csv` twice; 25 MB of GIFs and stills committed |

### What correlates

1. **Built outside the series, then merged.** Rows 12–17, 26–28, 30–31 are one cause. The same happened with Photo Booth v6, and you picked a rebuild on the repo's pycairo cast.
2. **The story was cut as a montage of 15 pictures, not staged as actions.** Rows 6, 7, 8, 24, 25: each shot is a good drawing, but the two things a mute viewer must see (the robot keeps the money; why he ends up on the steps) are never done by anyone on screen.
3. **Compositions were made for the wide and broken by the pushes.** Rows 18, 19, 20, as in lesson 289 ("three of four composition faults came from camera pushes").

### Protect list (proposed; yours to confirm)

1. The title and the label switch OUR MONEY → ITS MONEY.
2. "Trust me." and "Reinvesting." as the robot's only two lines.
3. Gold shades and chain; the shades lowered to recognise him.
4. The last coin lifted out of the cup and match-cut into the slot.
5. The upturned, shaken cup and the deadpan look at the camera.

## 3. The process

Each stage ends with stills or a film sent to you; nothing moves on, renders or is committed without your word. Work goes on its own branch (`made-me-rich-v5`), in `hoodyz/made-me-rich/v5/`; `v4/` stays untouched and is not imported.

### Stage 0. Decisions (/grill-me, before anything is written or drawn)

**Closed 13 Dec:** see [`v5/CONCEPT.md`](v5/CONCEPT.md) section 2 (ten picks plus the casino twist; they supersede the list below).

Recommended option first.

1. **Engine.** a) Rebuild in pycairo on the canon cast, with v4 as the board (as Photo Booth). b) Keep Node, redraw the cast to canon in JS and port the gates.
2. **The witness.** a) Eva is the passenger (one, in place of the two women); the cat on the steps beside him. b) Eva plus one friend. c) Keep the two strangers.
3. **The first second.** a) Frame 0 is already a tug-of-war: he hugs the piggy bank, the robot's hand is pulling the $100 out of its slot, "MAKE ME RICH!" over it (poses 03 and 04 exist). b) Keep the line first, the hand-over second.
4. **The turn.** a) Show it: at $1,000,000 he goes for the high five, the robot's hand passes his, shuts the laptop and carries it out; the label flips there. b) Keep the hard cut as the joke and flip the label on the cut. c) As built (flip at the shades).
5. **The slot machine.** a) Plant it: the laptop's "trading" screen in shot 3 is the same slot face, so 777 pays it back. b) Keep the casino as a surprise.
6. **Loop.** a) A causal loop: at the end a coin lands in the cup, he lights up and offers it, "Make me rich!", into frame 0; frame 0 is then a location-free close insert so the seam can be exact. b) Linear, ending on the deadpan, as v4.
7. **Length and cut.** a) About 20 s, 11–12 shots, none under 0.8 s (join arrival + driver and too late + departure). b) Keep 15 shots. c) Longer, about 24 s.
8. **Voices.** a) Your take of "Make me rich!" plus reactions (gasp, hopeful "oh", sigh); MY AI's locked voice for its two lines. b) Placeholders until the animatic.
9. **Polish rounds.** a) Two. b) One.
10. **Stepped or smooth.** a) Decide on the first motion test (rules-motion §5 is still open). b) Smooth, as Comfort Zone.

### Stage 1. Concept doc (`v5/CONCEPT.md`)

- Your idea said back in one line (who does what), before the doc is written.
- The series check scored on the IDEAS.md criteria (K1–K9); two weak answers send it back to premises.
- The protect list (section 2), as you confirm it.
- YouTube title, the bar label's two states and the frame of the switch.
- The five beats for cold tests: he gives the robot his savings; it becomes a million; he ends up begging; the robot arrives rich and takes his last coin; the robot wins, he has nothing.

**Gate:** your OK on the doc.

### Stage 2. Shot list and timing

- Per beat an action shot and a reaction shot, with size, camera, eyelines and the named speaker of each line.
- A **prop timeline** for every prop: piggy bank (whole, open, lying), stopper, $100, laptop, coin, cup (upright, upturned), sign, car, shades and chain, steering wheel, slot machine: the shots it is in and where.
- `timing.py` as the one source of frames: shots, lines, sound cues, the label switch. Music on a frame grid (lesson 289).
- Timing provisional until your takes exist: "real takes set the timeline".

**Gate:** your OK on the shot list. Re-derive the prop timeline whenever the order or the loop changes.

### Stage 3. Canon read and cast sheets

- Before any hand, arm or held prop: read the hands canon in DITreneris/uptimez (`canon_sync.py`, `setup()` on the current edition), `docs/rules-legs.md`, and list the applicable lessons by number in the reply. Repeated at every hand change.
- Cast from the repo: `hoody2`, `eva2` (`comfort-zone/cast_cz2.py`), MY AI (`perfect-date/characters/myai.py`). Size rule 1 : 1 : 0.6.
- New pose sheets, each with a black silhouette, at full size and 270 px: Hoody seated on steps with the cup and sign; Hoody hugging the piggy bank; MY AI at the wheel; MY AI in shades and chain (a costume flag, not a new rig); the two-finger coin pick (MY AI's claw, which you wanted as a series prop); Eva in the passenger seat.
- The v4 sheets are the acting brief: each of the 16 expressions and 12 poses is matched to a canon face or pose, or listed as new.

**Gate:** your "tinka" per sheet. Two failed tries at one pose: stop, options with pictures.

### Stage 4. Prop sheets

One sheet per new prop or new state (the thing, its silhouette, in the shot at full size and at 270 px). A prop that carries a transfer needs contrast against the set it lies on (the coin against the cup's dark inside; Comfort Zone's slippers).

**Gate:** your OK per sheet; only approved props enter a scene.

### Stage 5. Scene gates G1–G5 (one master scene file per set, stills after each)

- **G1 sets without people:** the room, the street, the casino. Prop registry with anchor, parent, scale, z-order, contact point and shadow. A safe-zone gate registers every text box (x 60–960, y 210–1600) and exits 1 on a miss.
- **G2 contact sheet:** seated on the steps, cup in the hand, sign against the knee, robot in the seat with both hands on the wheel, Eva in hers, piggy in his arms.
- **G3 object transfers,** each as key stills: $100 from him to the robot; coin from the donor into the cup; coin from the cup to the robot's fingers; coin into the slot; (if picked) the laptop leaving the desk.
- **G4 camera test:** every shot as a window on the master scene, props still, checked at the peak of every push: nobody cut by an edge, text in the zone, the thief whole in frame at the theft.
- **G5 loop test** (if a loop is picked): frame 0 and the last frame from one pose function, seam 0 of 255, every prop state and the bar label listed.

No animation until all pass. Props are measured per frame against the timeline, not looked at.

### Stage 6. Frame 0 and the first second

A full-size still of frame 0, then a 10 fps strip of frames 0–30, checked against "the first joke lands by 0:01, readable without sound". This is the stage to spend the most on.

**Gate:** your OK on frame 0.

### Stage 7. Voice

Your takes recorded; ear-fix before asking for a retake; the bubbles carry the words you say. Shot lengths in `timing.py` updated from the takes, and you are told what each change costs the opening.

### Stage 8. Blocking animatic (silent)

Key poses on their frames, hard cuts, no in-betweens. Then, in this order:

1. `hoodyz/motion.py` with `cuts.json`, plus the share of pixels changing per half second; named holds listed (the deadpan is one).
2. `perfect-date/v2/continuity.py` with the cuts and camera moves declared.
3. The episode's safe-zone gate.
4. A cold mute test: two fresh viewers, 4 of 5 beats each, asked **why** he is poor and **whose** money it is, not only what happened. Misreads listed even when the beats pass.

**Gate:** you watch it. One structural change per round, shown next to the version before. The same misread three times: change the gesture, not the timing.

### Stage 9. Hardest-move tests

One short clip each, approved one by one, at 540 px. Done: the bill tug; the car interior; the coin picked out of the cup (M2); the street staging of shots 6, 8 and 9 (the car's arrival and bounce). Left (Tomas 19 Dec, D2, riskiest first, D4): T7 the swing (shot 11), T9 the seam pinch (shot 14), T6 the missed high five and the laptop carried out (shot 3), T8 Eva sits and the $100 drifts into the cup (shot 13), T10 the slot reels and the coin into the slot (shots 2, 10). The v4 moves "shades lowered" and "cup turned over" are not in the v5 shot list. Working list: [`v5/FINISH.md`](v5/FINISH.md). Each move in four phases (anticipation, action, overshoot, settle), nobody starting on the same frame.

### Stage 10. Full motion and polish

The approved tests on their frames, in-betweens, breathing and blinks on every hold, secondary motion. Then the agreed polish rounds and no more. Changed frames go to you as stills first; no re-render after each small fix.

### Stage 11. Sound

The v4 cue sheet re-timed to `timing.py`; music on the frame grid; voices dry; no gag resting on sound. `qa.py` with `lines.json` after **every** mix change, each line swept ±0.1 s and ±1 dB and locked in the middle of the passing range.

### Stage 12. QA, hand-over, release

- `qa.py` GATE PASS (1080×1920, 30 fps, BT.709 tags, −14 to −16 LUFS, ≤ −1 dBTP, every line recognised), safe-zone gate, continuity gate, loop gate if looped.
- Audit triage for any outside review: OK / partial / fail table, what correlates, the protect list, at most two rounds.
- The README updated with status, decisions closed and lessons. Renders over 1080 kept out of git.
- You watch with sound. Commit and push on "tinka"; the cover (`/cover`), `POST.md`; merge on your word only.

## 4. What carries over from v4, and what does not

| Carries over | Does not |
|---|---|
| The beats and their order, as the board | The JS drawing code and both character designs |
| The 16 + 12 acting sheets, as the brief | Hands, title bar, bubbles |
| The street as one scene with camera windows | The 15-shot cut and its frame numbers |
| The coin trajectory and the match cut | Flite voices and the mouth levels made from them |
| The sound cue sheet and the synthesised motifs | The packaging scripts and zips |
