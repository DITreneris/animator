# E02 *Risen* · implementation plan v1 (22 Dec 2026)

From concept v6, shot list v1 (16 shots), the camera map (`split/s2_cams.py`), lessons v1. Process v1 stages, plan v4
§4 (the season addendum), CLAUDE.md. Every stage ends on a **stop** (Tomas's word) or a **gate** (measured, fails the
build). Nothing is committed without "tinka" on its stage; mp4 renders and contact sheets are never committed.

## 0. Close what is open (paper, one grill)

| # | Open | Draft / recommendation | Blocks |
|---|---|---|---|
| O1 | 5a → 5b cut is 1.2× (rule ≥ 1.4×) | A: 5b becomes a robot single (H-RCU) | stage 4 |
| O2 | The bag's geometry (H-DOOR found the Client's back is to the glass) | the bag goes in under the desk at his feet; seen from the side (K-SIDE) and from the hall (H-DOOR); E2-30's "foreground" moves to K-SIDE | concept v7 |
| O3 | Protect list: 8 items for 36 s | Tomas ranks; the bottom two are the first cuts if the cold test fails | stage 8 |
| O4 | On-screen words (DRAFT) | the strap DON · RISEN; the robot's RESTORED ✔ / RECORDING ●; the post's caption | stage 4 |
| O5 | What Mom carries | a coffee mug for Don's empty office | stage 4 |
| O6 | New looks | the stagehand (faceless crew: cap, black tee); Pam's S2 look in the café | stage 5 |
| O7 | Ledger S13 "Father's money is dirty" + the coalition row; D43 (Mom once) amended | write on Tomas's word | stage 1 |
| O8 | The Client's soft face (not in R1 v2) | carried by the Gemini paint of 4a | stage 5 |

**Stop 0:** Tomas's picks → concept v7.

## 1. Paper in step (no drawing)

1. **Concept v7**: O1–O8 picks; the bag geometry (E2-30 rewritten).
2. **Script v3** from concept v7 and shot list v1: every shot as a script section (action, lines, the caption/bubble
   place, SFX), the two-spaces line at each place change (lesson 257).
3. **Season docs**: `secrets-ledger-v1.md` S13 and the coalition (Mom, the robot; payoff E18); concept v4 D43 amended;
   `season-2-sheet-v2.md` row 02 (A + B + C by Tomas's call, the load exception recorded); `ruby-season-plan.json`
   unchanged (Ruby leads).
4. **Voice plan**: the bank first (none of the 11 lines is in it); voices per CLAUDE.md (Ruby `af_sarah` 1.05, Don
   `am_onyx`, the Client `am_fenrir` −4, Father the bank's voice, Mom F, the laptop `af_nicole` through a small speaker).

**Stop 1:** script v3 "tinka". Commit the paper on `risen`.

## 2. Sets and cameras locked (G2b)

| Step | Output | Check |
|---|---|---|
| 2.1 **K-SIDE** drawn: the office from the side, both on the TV, the desk's kneehole, the bag going in | `s2_kside_v1.py`, still | the bag legible at 270 px (lesson 229) |
| 2.2 **The gold sun panel** behind the guest chair in the studio (the crop's halo; a new prop on the approved studio, opt-in) | `studio_downtime_s2` opt-in flag, still | studio v3 C md5 unchanged with the flag off |
| 2.3 ST-BTS v3: the pendants out, the stand-ins replaced by rig work frames later | still | one horizon |
| 2.4 Hall: the plant off Mom's head (move the mark, not the set: `split-hall-set-v1.md` first) | still | set gate |
| 2.5 H-R reframed under the S2 TV (signs whole or out) | still | sign check |
| 2.6 **Camera sheet v2**: all cameras of the 16 shots with stand-ins, top-down plans, the E02 table; the cut rule checked per cut | `s2_cams_sheet_v2.png` | ≥ 1.4× or a new subject at every cut |
| 2.7 **Blocking sheet for the hardest shot** (7a, the paper studio): who stands where, the ladder, the push, Pam; two real camera frames | sheet | 2 cold viewers: "who holds the halo, who is waiting" |

**Stop 2:** cameras and sets "tinka" → `s2_cams.py` numbers locked (a change after this is a doc change first).

## 3. Hands named (before any figure is drawn)

`docs/rules-hands-and-phones.md` section 0, HANDS.md. One row per job, or a new row:

| Shot | Who | Job | Row (to name) |
|---|---|---|---|
| 7a | Ruby | pushes the crew's wrist down, eyes on the lens | `palm` push (new job if no row) |
| 7a | the stagehand | two hands on the broomstick, arms up | `board_two`-like (new row) |
| 4a | the Client | the cup forgotten, tilting | Gemini paint (HANDS.md step 0) |
| 4b | the bodyguard | sets the bag down, slides it under | Gemini paint |
| 5a | Mom | the mug drops from her hand | `quiet` after the release |
| 1a/3a | Ruby | the hand mic | Ruby P3 library's mic hand (approved) |

**Gate:** each row named in the reply before drawing (CLAUDE.md 4); new rows written to the rules page.

## 4. Work frames (our rigs on our cameras, with hands)

`e02_work_frames.py` (season-2 pattern of `work_frames_s2_hands.py`): for each of the 16 shots, the camera's set and our
rigs at their marks, **with code hands** (Gemini never gets a handless figure), plus the same frame with hands "none"
for the cut. Sheets of six, by place:

| Sheet | Shots |
|---|---|
| A studio | 1a, 1b, 3a, 3b, 7a, 8 |
| B office | 2a, 2b, 4a, 4b |
| C hall | 5a, 5b, 6a, 6b, 6c, 6d |

Checks on every work frame: G3 (faces in the band, out of y > 720 and the rail x > 470 for y 380–860), the set gate,
the eyelines (who looks at whom, from the shot list), the cut rule between neighbours.
**Stop 4:** the three sheets "tinka".

## 5. Gemini order 14 (the S2 looks and hands on our frames)

`gemini-orders/14*_e02_*.txt`, one prompt per sheet, as order 13: the reference looks named (Don S2, Ruby P3, the
Client's ring look, Father, the bodyguard, Mom, Pam S2, the stagehand), "keep the frame, the camera and the set
exactly; repaint the figures and their hands". Tomas generates and uploads; a failed paint gets one redo prompt, then
options (the stop rule).
**Stop 5:** the paints "tinka".

## 6. Cut and compose (the stills)

1. Cut each figure by difference against its handless frame near the wrists (the canon method of order 13).
2. Faces: Don's from his library (RISEN 120, DOUBLE TAKE 115, PROUD 75–77, THAT'S ME? 101; D79); Sofía not in E02; the
   Client's soft face from the 4a paint; Mom's DONNIE from the paint; the robot's and the laptop's screens in code.
3. On-screen words in code (picked wordings), checked at every crop edge (lesson 295).
4. Lines: the show's caption for 1a, 3a, 3b (live); bubbles for the office and the hall (rules-bubbles: name the place
   per line first); the laptop's line as its screen text.

**Gates (G3, set, bubbles):** dead zones measured where the rig drew the faces; `speech_gate` on every line frame; the
set gate; the board under the mock app overlay.

## 7. Board v1

16 stills at 540 and a 270 px sheet, numbered with times. **Stop 7:** board "tinka".

## 8. Cold mute test (G4)

Three fresh viewers on the whole board (every still, numbered, plus the loop question), then the targeted questions:
"who sees the bag, and what does she do?", "who is waiting in the café, for whom?", "is the halo real?".
Pass: 4 of 5 beats each. A beat all misread the same way is a staging fault: one fix, one retest; the same misread
after two fixes → cut the shot and carry its thread elsewhere (the protect list's bottom two first, O3).

## 9. Voices and timing

Takes per line (Kokoro, dry), Tomas picks; each take checked with silence after it; `e02_timing.json` from the measured
lines (lesson 458), not from this plan. **Stop 9:** takes picked.

## 10. Motion tests (stage 6)

Code or Runway per shot (skill `runway-shot-from-canon`), strips at 10 fps before any film render:
the halo slip and the scoot (1a/1b, the 0:01 physical joke); Ruby's turn to the lens (3a); the nod and RECORDING ●
(6c/6d); the ladder's wobble and Ruby's push (7a). Three cold viewers on the strips for the twist (6a–6c): "did she see
it, how can you tell" (as E04). **Stop 10:** strips "tinka".

## 11. Rough cut 540 and G5

The film module (`e02_scenes.py` as the one source, `V` names the build); music from the bank (E01's news theme A once
uploaded); captions; the QA worker: format, loudness on the AAC, Whisper on every line in the mix, text boxes, frame 0
held ≥ 0.4 s and the seam, continuity spikes against the declared cuts, the cut gate (`rv_cut_gate` rules), every
shot-keyed table against the cut. **Stop 11:** rough cut reviewed (one working version; notes on one list).

## 12. Review rounds, master, release, close

At most two review rounds (G6 triage tables). 1080 master at 2×, PSNR against the checked 540. Cover from
`cover_e01_v2.py`. Tag `uptimez-s2e02-v1`. Close: kept takes to `voice-bank/`, the bed to `music-bank/index.json`, the
reaction rows and eyeline shots to the reaction library, the cameras' final numbers in `s2_cams.py`.

## Order and size

Stages 0–1 are paper (one sitting). Stage 2 is the largest drawing block (K-SIDE, the sun panel, the blocking sheet).
Stages 4–6 depend on Gemini turnaround (three sheets). Stages 9–10 can run in parallel with 6–8. The film is not
rendered before stop 10.
