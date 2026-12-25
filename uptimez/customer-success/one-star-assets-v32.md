# One Star v32: the assets plan (Gemini hands and backs, Runway entrance and exit)

Tomas, 21 Dec: "taip pat reikia kliento nugaros, ir įėjimo išėjimo su runway, o kitus generuosim su gemini, paruošk
planą". This page is the work list for the hands and the moving shots of v32. It belongs to
[`one-star-plan-v32.md`](one-star-plan-v32.md) (stage 3 for Gemini, a stage 6 step for Runway) and follows its
section 7b (v31's hands against the canon). If a canon page disagrees, the canon page wins: `HANDS.md`,
`docs/rules-hands-and-phones.md` (uptimez main), uptimez `docs/cast-pose-library-v1.md`, `docs/asset-library-v2-plan.md`,
lesson 300 (*The Big Bang*: Runway from canon keys), the skill "runway shot from canon".

## 0. Rules for every asset here

1. **Nothing is painted before stage 2's cameras.** A Gemini paint is made on a v32 work frame: the canon room
   through the shot's own camera, the cast at their marks. A paint made on any other frame does not fit.
2. **One paint per rig pose**, laid in the rig's own coordinates, serving every shot of that pose (E16's way,
   `pic_hands/e16_pose_rows/index.md`). A held prop's hand changes in every shot or none (`HANDS.md` 6).
3. **Gemini is never given a figure without hands** (Tomas, 20 Dec): the work frame has the rig's own arms and canon
   hands drawn as the guide, and a second file is a sheet of hand examples from that character's Gemini library.
4. **Prompts are self-contained** (Tomas, 6 Dec): they never say "the first image"; each prompt names the one file
   it goes with, or describes the reference in words. Tomas runs Gemini; I prepare the work frame, the hand sheet
   and the prompt, then cut out what he brings back.
5. **The cut-out** is taken only where the paint changed (the hands and what they touch), against the same work frame
   drawn without the rig's hands (`ctm_big_hands.py`'s method; E16 `rv_gemini_work.py` for the work frames).
6. **Every result goes through the hands page:** the still at full size and at 270 px, `canon_picture.check` (its
   plant must fail), the work order's checklist (a head, two arms, two hands for everyone). Gemini still paints bad
   fingers and nails: replace them from the library, don't re-ask (lesson 300).
7. **Runway keys are ours** (lesson 300): the work frame with the Gemini hands already in, never a silhouette rig.
   Every spend gets Tomas's yes with its price first; at most 2 files per upload (Tomas, 20 Dec); the counter and
   "Generating" are checked before Approve.
8. **Two failed tries at one paint or one take: stop** and bring options with pictures.
9. **The Client is drawn with `client_ps.client`** (his canon rows C1 and K1 were painted on it), not `client_ob`.

## 1. Gemini: what is reused, what is painted

Ids: `OS-<who><n>`. Status: **CUT** an existing cut-out of the same pose, re-laid and checked; **PAINT** a new paint
on v32's work frame from the named library cell; **ROW** no canon row yet: three black silhouettes at 270 px, two
cold viewers, a new row on the rules page, then the paint.

### Don

| Id | Shots (v31) | Pose | Reference | Status |
|---|---|---|---|---|
| D-stand | 2.1, 3.1, 3.5b, 5.4c | hands hanging | E16 `D-stand_cut.png` | CUT |
| D-point | 1.4 | raised finger to the robot's visor, the other hanging | E16 `D-point_cut.png` | CUT |
| OS-D1 | 1.1 (0.0–0.4), 2.1 | the phone in one hand at his chest, the other hanging | Don D1; Sofía A1 for the phone hold | PAINT |
| OS-D2 | 1.1 (0.6) | relief: both palms on his chest | Don D9 | PAINT |
| OS-D3 | 1.1 (0.4–0.9) | both arms thrown up in shock | — | **ROW**, then PAINT |
| OS-D4 | 1.1 (1.0) | horror: both hands on his head | — | **ROW**, then PAINT |
| OS-D5 | 3.1 | points level at the robot, the other hanging | Don D6 | PAINT |
| OS-D6 | 3.3 | holds the printout up by its top corners, two hands | Don E1 / D-report (the sheet), `board_two` | PAINT |
| OS-D7 | 6.6a, 6.6 | the phone clutched in both hands at his chest | Sofía A7 (two hands on a phone) | PAINT |

### The Client (front)

| Id | Shots (v31) | Pose | Reference | Status |
|---|---|---|---|---|
| C1 | 3.2, the walk's end | both hands hanging | E16 `C1_cut.png` | CUT |
| K1 | 4.2b | one hand in his trouser pocket, thumb out; the other hanging | `client_hands_cut.png` | CUT |
| OS-C1 | 3.4b | holds the plan's lower edge in both hands | Client D16 (hands on a flat thing), `clutch` ×2 | PAINT |
| OS-C2 | 3.5 | the crumpled printout raised in his fist, the other hanging | Client D11 (the arm up), `fist`; the ball from F6's prop sheet | PAINT (after the prop sheet) |
| OS-C3 | 4.3a | pulls strip 7 out of his pocket, holds it at his chest (close) | K1 (the pocket), Client S sheet (a paper held) | PAINT |
| OS-C4 | 5.1 | his phone held out toward Pam | Client D1 + Sofía A8 (offering a phone) | PAINT |
| OS-C5 | 6.1 | his phone at his chest, the thumb typing | Sofía A5 (thumbs typing), Client D1 | PAINT |

### The Client from behind (his back)

v31 draws his back with shapes local to the scenes (`cs_scene3.back`), not a canon drawing. v32 paints it.

| Id | Shots (v31) | What shows | Reference | Status |
|---|---|---|---|---|
| OS-CB1 | 3.3, 4.1 (and any over-the-shoulder shot stage 2 keeps) | the back of his head, neck, shoulders and jacket in the foreground, cut by the frame's bottom edge | Client T sheet, the back cell (`client_gemini/library_v2/client_library_T_turn.png`) | PAINT, one paint per camera size |
| OS-CB2 | 4.3s | from behind: his raised arm holding strip 7 up, the back of his head | Client T (back) + Client D11 (the arm up) | PAINT |

The back has no hands rule to break except OS-CB2's raised hand (a `clutch` on the strip seen from the back of the
hand). The jacket's colour, collar and hair are checked against the front rig in the same shot's neighbours.

### Pam

| Id | Shots (v31) | Pose | Reference | Status |
|---|---|---|---|---|
| OS-P0 | 4.4, 5.4c | hands hanging | Pam D1 | PAINT |
| OS-P1 | 4.1 | the STOP palm raised (F10), the taped roll held to her chest in the other hand | Pam G5 (stop) + the row "a stick held to the chest" (`wrap_palm`) | PAINT |
| OS-P2 | 4.2b | points down at his pocket | Pam D7 | PAINT |
| OS-P3 | 5.1 | her phone in one hand | Pam E2 (desk phone) / Sofía A1 for the hold | PAINT |
| OS-P4 | 6.3 | at her desk, turns her phone face down with a flat hand | Pam D16 | PAINT |

### Sofía

| Id | Shots (v31) | Pose | Reference | Status |
|---|---|---|---|---|
| S2 | 6.5, the hanging hand in 3.2 and 5.1 | hands hanging, red manicure | `sofia_hands_cut.png` | CUT |
| OS-S1 | 3.2, 5.1, 6.5 | the clipboard held by its lower edge at her hip (or under her arm in 6.5) | the HR-card paint (*Approved.* 2.5, 6.8: `sheet_hold` at the hip), Sofía A sheet | PAINT |

### Stays in code (canon rows with functions)

The robot (rest and gripper: the catch, the toss back, the HUMAN sign); the inserts 3.4 (`point_t`), 5.2 (`pinch`
v9.1, the pen), 5.3 and 6.2 (`tap_insert` v10).

**Count:** 5 cut-outs reused (D-stand, D-point, C1, K1, S2), 18 paints (Don 5, the Client 5 front and 2 back, Pam 5,
Sofía 1), 2 rows to make first (OS-D3, OS-D4). The list is checked again after stage 2: shots that end up
in the same pose share one paint.

## 2. Runway: the Client's entrance and exit

**Changed 21 Dec (Tomas, the 2a v2 grill: "Kodas iš CTM ėjimų"): R1, R2 and R3 are built in code from *Coming to
the Meeting*'s canon walks, not in Runway.** Reused: the legs rows `side` (`motion_on3.stride`) and `toward`
(`bp_leg_side.front`, `ctm_legs.front_walk`, `stance_blend`), the Client's front-walk legs library (uptimez
`pic_legs/client_gemini/`, row `toward (paint)`), `ctm_walk21.py` (the Client's walk toward the camera, the rig
growing by depth, the planted boot held), the step toward another person (`ctm_motion.step22`, 2.2's Gemini keys),
the step onto a mark (`mark25b`). Runway keeps R4 (the crumple) and R5 (the pocket): **256 credits** for one take of
each. The table below stays as the record of what R1-R3 were to show; the shots are the same, only the method changed.

Both are organic, many-part moves (a door, a walk, a turn): the skill's step 0 says Runway. Seedance 2.6, 720p,
native audio off.

| Id | v31 shots it replaces | The take | Keys | Length | Credits |
|---|---|---|---|---|---|
| R1 entrance | 3.2 (2.0 s; after the roll bumps the door and the calendar tears) | The Client pushes the glass front door open and walks in; Sofía steps into his eyeline (lapel, earring); he walks past her, eyes on Don; the 7 strip peeks from his pocket. Locked camera. | **first + last**: first = the door closed, the Client behind the glass (C1 hands), Sofía at her mark (S2 + OS-S1); last = the Client at his mark for 3.3, Sofía turned after him | take 5 s, cut to ~2.0 s | 160 |
| R2 exit | 6.1 (1.0 s) | The Client, his phone at his chest (OS-C5), turns to the door, pushes it and walks out; the door swings shut. Locked camera. | first = the work frame with OS-C5; (last only if the door must land shut on a given frame) | take 4 s, cut to ~1.5 s | 128 |
| R3 turn for the door | 3.5 → 4.1 (v31: a cut) | After "Is this a joke?" the Client turns from Don toward the front door and takes a step; Pam steps into his way with her taped roll under her arm. Locked camera. | first = the work frame after his line (OS-C2 or C1 hands, Pam at her desk mark with the roll, OS-P1's arm down); last = Pam in front of him at the door, the STOP palm not yet up | take 4 s, cut to ~1.5 s | 128 |

Tomas, 21 Dec: "daryk ir 3, galim iki 5 runway padaryti"; R4 (crumple) and R5 (pocket) picked ("proceed", 14:40), section 2b.

**Budget (from 21 Dec, R1–R3 in code):** 256 credits for one take of R4 and R5, 512 at most with one retake each (rule 8 stops there). Each spend is
asked with its price first.

**The prompt** (per lesson 300): flat 2D cartoon, paper cut-out, thick dark-brown outlines, no shading; "locked static
camera, no zoom, no pan"; the action with times ("at about 0.5 s he pushes the door", "from 2.5 s he walks past
her"); who stays still (Sofía in R2, everyone but the Client); "keep faces, hands, clothes and the room exactly as
drawn"; "no new people, no text changes". The Client's walk: the W and T sheets (`client_library_W_walk.png`,
`client_library_T_turn.png`) are references for the prompt's words only; they are not uploaded with the key unless
Tomas says so (2 files per upload).

**Reading the take:** a grid at 0, 0.4 … 4.0 s (`rw_os32_R1_v1_grid.png`), then the file at full size on his hands,
the strip in his pocket, the door and Sofía. Logged in the ledger with credits left.

**The cut:** speed and in/out to the shot's length; hard cuts at both ends; the 7 strip visible at the cut-in. The
sound (the door, steps) is placed on its contact frames (lesson 302.1).

## 2b. Up to five Runway shots: the candidates for R4 and R5

The skill's step 0 decides: Runway for an organic, many-part action (hands and paper, a door, a walk); code for a
timing gag that must land on a frame (a hit, a catch: Runway reversed *The Big Bang*'s 2.2), small atmosphere, and a
canon pose moved. Candidates in One Star, for Tomas's pick:

| Id | Shots | Action | Why Runway | Against |
|---|---|---|---|---|
| R4 crumple | 3.4b → 3.5 | the Client crumples the AI plan into a ball in both hands, then raises it | paper deforming in two hands is many-part; it shows the ball is paper (F6) and is action in place of a held screen (F4) | his face must stay readable through it |
| R5 pocket | 4.2b → 4.3a | his hand goes into his pocket and pulls strip 7 out; he looks at it | the story's reveal, a hand and paper out of a pocket; v31 cuts from pocket to strip in hand | K1's hand in the pocket must match the key |
| (R6 printout) | 3.1 → 3.1b | the robot prints the long sheet; it runs across the floor and bumps the front door | paper motion | v31's code version reads, and the bump is a timing gag |
| code: the opening | 1.1 | the phone leaps, bounces off the robot, the catch, 1/5 on the visor | — | the 0:01 joke is a catch on an exact frame with text on the screens: code (step 0) |
| code: the throw | 3.5 → 3.5b | the ball thrown, hits Don's head | — | a hit gag on a frame, already built in code with the whip (v24–v26) |

**Picked: R4 and R5** (Tomas, 21 Dec 14:40). R6 stays code, as v31.

## 3. Order

| Step | What | Needs | Tomas |
|---|---|---|---|
| A | Stage 2: the room, the cameras, the marks | stage 1's word | stills |
| B | Rows OS-D3, OS-D4: silhouettes, 2 cold viewers, the new rows | — (can run beside A) | the rows |
| C | F6's prop sheet: the crumpled printout as paper | — (beside A) | "tinka" |
| D | Work frames + hand-example sheets + prompts for every PAINT, by character (the Client first: R1 and R2 need his hands) | A, (B, C for their poses) | he runs Gemini |
| E | Cut-outs, laid on the rigs; the hands sheet of all v32 poses at full size and 270 px; `canon_picture` | D's paints | "tinka" per character |
| F | Runway keys R1–R5 (work frames with E's hands; R4's paper is the AI plan as drawn, R5 starts from K1) | E for the Client and Sofía | the keys, then each spend with its price |
| G | Takes read, cut, joined into their sequences | F | the sequence |

Files: work frames, prompts and paints in `customer-success/gemini/` (as `coming-to-the-meeting/gemini/`); cut-outs
beside them with their `.json` placement; Runway grids and takes not committed (renders), the ledger rows committed.
