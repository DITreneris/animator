# Season 2 · E01 *Breaking*: how the film is made (production plan v1, 21 Dec 2026)

Paper only. This is the series process (`../../../series/production-process.md`: one scene file, checks that fail the build, five stops, version budgets) adapted to season 2's mixed pipeline: our rigs and split sets, Gemini paints for hands, and Runway takes laid in as footage. The input is script v2 (`e01-breaking-script-v2.md`, 13 lines, all picked, about 41.5 s).

## 0. What is different in season 2

| Series rule | Season 2 / E01 |
|---|---|
| Everything drawn by our rigs | Three sources per shot: **code** (rigs on the split sets), **Runway takes** (organic motion, already shot), **TV textures** (Ruby's P3 loops on every screen). The scene file says which, per shot |
| The scene file generates the board | It also places the takes: file, in/out, crop, and which frame of the take is the shot's key |
| The loop: frame 0 and the last frame drawn by the same code | Frame 0 is a **Runway frame** (P5, frame 0). The last frame is that same PNG, held: the seam test compares them |
| Hands from the job table | Unchanged. A Gemini paint is the hand only after it is cut out and named as a row; Runway takes start from keys with canon hands (lesson 301) |

## 1. Every shot and how it is made

| Shot | Beat | What | Made by | From | New work |
|---|---|---|---|---|---|
| 1a | 1 | Pam fires at the steam; Ruby in foam | **Runway P5**, re-dressed into the studio | `runway/p5_redress.py`, approved 20 Dec | none |
| 2a | 2 | Recap on Ruby's studio screen | E17 talkboard v4, 0:45.6–0:48.5 at ×1.26, cropped 1.7:1 into the screen box | `e01_screen.screen("breaking", picture=…)` | none (Tomas 21 Dec) |
| 3a | 3 | Pam's answer, mic from the edge, strap | code: Ruby + Pam seated (T sheets), studio C v3 | `studio_downtime_s2.py`, I sheet | the PAM · OFFICE MANAGER strap; mouths |
| 4a | 4 | The robot hands Sofía the coffee, bows, heart | code on split D | `split_s2_v1` hall | robot bow (code, lean at the hip), heart screen state, **cup handover hand row** |
| 5a | 5 | Ruby SADLY; MISSING → DECEASED; foam slides | code: Ruby R05 + studio screen | Ruby library, studio | DON · CEO portrait, the tag flip, foam states |
| 6a | 6 | The reveal: TV, Don waves, Father turns | code on split V1, office hands O3 | `office_hands_s2.render_gemini` | Father's head turn (0.6 s), Don's wave row, P3 loop on the office TV |
| 7a/7b | 7 | Don opens his arms; the nameplate tap; the nod; the glance | code on V1 | same | CEO nameplate prop, Don's open arms row, Client's tap (rig hand on the nameplate) |
| 8a | 8 | The office TV breaks up; the remote fix; "Now." | code + **Runway P4** cut 2.0–3.2 s | `runway/p4_cut_v1` | the break-up effect (blocks), the remote prop matching P4 |
| 8b | 8 | Ruby melts off air, back on | code: Ruby faces | library R01/R02 | the "real smile" face (0.4–0.6 s): a new Ruby state, look sheet first |
| 9a | 9 | Don leans in: "Hi, Dad!"; Pam freezes | code: the call picture inside the studio screen | V1 render as the call feed | Don's lean (code, hip), the call frame in the studio screen |
| 9b | 9 | "A little tighter, please." The call zooms; "Perfect." | code: a zoom inside the call picture only | same | none beyond 9a |
| 9c | 9 | The office TV shows only the Client; Father watches it | code on V1 | same | the cropped call as the office TV picture |
| 10a | 10 | Clean Ruby lifts the mug; steam; Pam's hand starts | code → P5 frame 0 held | P5 take frame 0 | foam's last drop; steam (code puffs); the match to frame 0 |

**New Runway spend: none planned.** Every organic move is already shot (P5, P4, P3a–c). The bow, the lean, the head turn, the wave, the zoom and the steam are code (Runway pack rule 3). A reserve of 256 credits (two takes) only if a motion test fails twice in code; any spend still needs your yes with the price. Credits now: 5,899.

**One Ruby (21 Dec, Tomas):** all studio shots, beat 5 and the TV pictures use the P5 Ruby (Gemini on P5 frames); P3a–c are not used in E01 and stay for E02 on. Shots 5a, 6a (office TV) and 4a (hall TV) change accordingly.

## 2. Stages for E01, with your five stops

| # | Stage | Out | Pass | Stop |
|---|---|---|---|---|
| 1 | **Script** | script v2 | G0, G1, 13 lines picked, R3 triaged | **1** (you approve v2) |
| 2 | **Voices** | 13 dry takes, `e01_timing.json` | Whisper on each take with silence after it; the real length within 40–45 s | **2** |
| 3 | **Assets** | prop and state sheets, hand rows (§3) | each sheet looked at full size beside the cast; earlier films rebuild md5-identical | — |
| 4 | **Scene file and layouts** | `e01_scenes.py`; one layout per beat on its set | G2 (action + reaction per beat), G3 dead zones measured where the rigs drew, `set_gate` on V1 and D, the speech gate on every line | **3** |
| 5 | **Board** | one key per shot (14), 540 px | G4: three cold viewers, the loop question, the direct questions (§5) | — |
| 6 | **Motion tests** | the four hard moments (§4) at film rate | two cold viewers on 8 fps strips | — |
| 7 | **Animation** | the beats at 1080 (2×), 15 drawings/s acting, 30 fps camera; takes laid in | `uz_check` every frame; before/after strips for each change | — |
| 8 | **Rough cut with sound** | the film: voices, effects, news bed, music | G5 in full, the seam test, G4 cold viewers | **4** |
| 9–10 | **Polish, reviews** | up to 5 versions; review triage | G6: two rounds | — |
| 11 | **Master and cover** | 1080 master, cover (`/cover`) | G5 on the final AAC; cover at 120 px | **5** |
| 12 | **Close** | `e01-breaking-film-v1.md`, lessons, ledger | commit and push when you say | — |

**Version budget:** layouts 3, each motion test 3, film 5 from the rough cut, reviews 2 rounds. Three fixes that don't land on one beat cut the beat.

## 3. Stage 2 and 3 in detail

**Voices** (dry, no room; each checked with silence after it):

| Who | Voice | Source |
|---|---|---|
| Ruby | voice C, `af_sarah` 1.05, TV-news pauses | *HERO SAVES TWO* (`ruby-tv/ruby_tv_voices.py`) |
| Pam | voice A, `bf_emma` | `sound_xmas.pam_line`, as in *HERO SAVES TWO* |
| Sofía | `af_bella` | series |
| Don | `am_onyx` | series |
| The Client | `am_fenrir` −4 semitones, flat | `sound_ob.client_line` |

**Assets, in build order** (one sheet each, shown to you before use):

1. Ruby's foam states: lump, smaller, gone, the falling bit (match P5's foam).
2. DON · CEO portrait with the MISSING → DECEASED tag; the red BREAKING block with UPTIMEZ HQ EXPLODES.
3. CEO nameplate; the remote matching P4's; the call camera on the office TV; the TV break-up blocks.
4. The robot: heart screen state, bow with a cup.
5. Ruby's "real smile" (a new state beside R01, R05).
6. **Hand rows** (HANDS.md first, a row before any drawing): Sofía takes a cup from the robot (handover); Don's wave; Don's open arms; the Client's tap on the nameplate; Father's hands at the waist (O3, exists). Legs: the hip lean for Don and the robot (`docs/rules-legs.md`).

Before stage 4, the episode lessons file (`e01-breaking-lessons-v1.md`, CLAUDE.md step 1) for signs, mouths, TV pictures and the split sets goes to you.

## 4. The hard moments (motion tests, stage 6)

1. **The seam:** shot 10a into P5's frame 0: the foam gone, the mug and the steam phase matching.
2. **The crop:** 9a–9b, Don's lean and wave, Ruby's held look, the zoom pushing him out: it must read as her choice.
3. **The remote fix:** P4's 1.2 s laid into V1 with the break-up, the click and "Now." on one frame.
4. **The reveal:** beat 6 in R3's order, one thing at a time (portrait, Don, Father turns, back).

## 5. Direct questions for the cold viewers (stages 5 and 8)

1. Is the man waving in the office the man on the TV portrait?
2. Who is the older man beside him, and what does he look at?
3. Why does the picture on the call get closer at the end, and who decided it?
4. What does the man on the throne do to the remote, and how does the woman on TV react?
5. Does the end lead back into the start? What happens next?

## 6. Risks

| Risk | Plan |
|---|---|
| E17's blast footage is not locked | a placeholder card in beat 2 until it is; the cut runs without it if needed (protect list: the recap goes first) |
| P5's foam differs from our code foam | build the foam states from P5's frames, not from scratch |
| The seam on Runway footage | frame 0 = P5's frame 0 as a PNG; the last frame is that PNG held 0.4 s; `check_film` loop test on the final file |
| Too much in beat 6 on a phone | R3's order; G3 at 270 px; the cold viewers' question 1 |

## 7. Next step

Stop 1: your approval of script v2. Then stage 2, the 13 voice takes and the timing file, sent with the Whisper results.

## 8. Stage 3 locked (21 Dec, Tomas: "Good, tvirtinam E1")

| Asset | File / code | Note |
|---|---|---|
| Script v2, 13 lines | `e01-breaking-script-v2.md` | stop 1 |
| Voices, timing | `voices/`, `e01_timing.json`, `e01_voices.py` | stop 2 |
| Foam states 1–3 | `runway/e01_wipe_key_gemini_v1.png`, `runway/e01_sadly_key_gemini_v1.png`, P5 frame 0 | beat 3 opens on the key (B) |
| Ruby's studio screen | `e01_screen.py` | BREAKING NEWS / UPTIMEZ HQ EXPLODES; E17 talkboard 0:45.6–48.5, no bubble; MISSING → DECEASED, DON · CEO |
| Office props | `e01_office_props.py` (sheet v2) | CEO card, call cam, break-up with Ruby's smile kept; the remote is P4's |
| Office cast | `e01_office_don.py`, `split/gemini/e01_don_*` | Don left (STAND, WAVE, OPEN), Client centre in the brown chair, Father right |
| Hall | `e01_hall.py`, `split/gemini/e01_hall_sofia_s2_gemini_v1.png` | Sofía in her S2 look (D30), the robot's heart and the mug |
| One Ruby | D (script v2) | the P5 Ruby on every screen; P3a–c kept for E02 on |

Open on the list: SOFÍA badge letters (code), the "RUBY LOOKS AMAZING TODAY" strip on the office and hall TVs (replaced when the screens are composited), hall camera push-in for 4a (board).
Next: stage 4, `e01_scenes.py` and the board (14 keys), then three cold viewers.

### 21 Dec: board v6 (cold tests v1, v2, v5 and R6)
- **5b added** (Tomas "darom 5b"): the obituary full screen, 13.9–14.5 s, MISSING struck then DECEASED; the same card the office TV carries in 6a. Taken from the silent head of beat 6 (now 14.5–18.3); length stays 42.3 s. `e01_timing.json` beats edited by hand (`e01_voices.py` writes lines only).
- One picture depth: TVs carry a broadcast cut (`e01_board.broadcast`), never a 9:16 master with its own screen; the call is a news split (`split_call`).
- Father looks up at the TV: `dh_cast.FATHER_LID` (opt-in) + `e01_office_don.FATHER_LOOK`.
- Gemini faces pasted on our frames: Sofía's smirk (4a), Ruby's real smile (8e, colour matched with `split/gemini_match.py`).
- v5 cold test (3 viewers): every beat read; open only what sound must carry (who asks for the zoom, why the hall matters).

### 21 Dec: stage 4, the scene file (`e01_scenes.py`)
- 20 shots with times (contiguous 0–42.3 s), how each is made, action + reaction (G2), every line placed in a shot with its speaker on screen or off.
- G3 measured on the keys: faces from eye pairs (white + pupil, skin below, brow/hair above), text boxes from the code. Not measured by the eye test: 1a (foam), 8e (eyes closed), 5b (by the code's numbers); the table mugs in 5a/10a are listed as not faces. The Client's heavy-lid eyes are not picked up either: checked by eye on `e01_scenes_gate_v1.png`.
- Faults it found and fixed in board v7: 7a push put Father's face in the button rail and cut the TV's DECEASED (now 1.43x on Don + Client, below the TV text); 7b back to wide (the glance needs Father); 9b call crop 20 px right; the PAM strap out of the rail and the bottom quarter (x 470–900, y 1388); 5b portrait 800 px.

## 9. Released: E01 *Breaking* v1 (21 Dec, Tomas: "turim galutinį filmą 1080, tvirtinam")

- **The film:** `e01_breaking_v1.mp4` (local `out/`, not committed), cut v13 + sound = rough v9: 1080×1920, 30 fps,
  1337 frames (44.57 s), BT.709, AAC 48 kHz; −15.0 LUFS integrated, −1.7 dBTP; seam (last → first frame) 1.18/255;
  md5 `b09474963b4296a99f371a19b3a9d5ef`. Rebuild: `e01_cut.py` (V = "v13"), then `e01_sound.py <cut> <out>`.
- **Gates at release:** scenes gate clean; motion gate PASS (longest hold 28 frames); speech in the final mix PASS
  except "Not now." 1–2/3 (the recognizer repeats "not"; 6/6 alone; Tomas listened: fine); bubbles: every video line
  `below`, live lines in the show's caption (rules-bubbles, lesson 303); cold mute test 2: ~3.5/5 beats, the remote
  3/3, Pam's spray and the hall cutaways carried by sound.
- **Cover:** A v2 *GOOD PHOTO.* (`covers/cover_e01_A_v2.png`, `cover_e01_v2.py`). Open: Dad's half face in the
  button rail.
- **Pinned:** git tag `uptimez-s2e01-v1`. From here the film is frozen (CLAUDE.md "Never break earlier work").
