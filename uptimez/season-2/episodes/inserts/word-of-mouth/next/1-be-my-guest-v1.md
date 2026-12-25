# 1 · "Be My Guest" · film plan v1 (24 Dec 2026)

Paper only. **His** = Tomas said it. Everything else, every line included, is a proposal. He has not said "darom". Short names: `v4` = `wom_don_podcast_board_v4.py`, `v5` = `wom_don_podcast_audit_v5.py`, `v6` = `wom_don_podcast_benny_v6.py`, script = `scripts/wom-don-podcast-script-v1.md`.

## 1. The joke, and why now
**Vale charges Don by the word, so Don's father pays double to make him stop.**
From E04: Benny has bought FIND from Don. To *BAGELS*: Vale has tried Benny once and heard no. To *Golden Lion*: Father already knows Vale's prices.

## 2. The machine
- **Wants:** Don wants to talk; Vale wants whoever pays for him. **Mechanism:** every word costs $100 (his).
- **Status:** Don: salesman → guest → bill. Father, who pays for everything, buys the one thing Don cannot give: silence.
- **0:01:** Don's finger is up; Vale, looking at us, presses the edge of a bagel; it flips onto the finger.
- **Loop:** last picture, OFF AIR, Don's finger up; frame 0, the same finger at the kiosk, no bagel yet.

## 3. Locked shot table: 30.3 s
Seconds are estimates (about 2.6 words a second plus pauses) until there are takes.

| # | s | Picture | Line | Asset |
|---|---|---|---|---|
| 1 | 1.2 | Kiosk from inside. Don's finger up, held 0.4 s. Vale's finger presses a bagel's edge; it flips over and lands on Don's finger. Vale never looks | | `v6.hook`; Vale `vale_press` (`location-pack/vale/gemini/people/31b_vale_moves_A.jpg`, cell 0); `B3.bagel`. Flip: NEW, code |
| 2 | 1.4 | Vale to Benny (to us). The bagel still turns on the finger | VALE "You need an ad." | `v6.ask` |
| 3 | 1.9 | Benny, proud; the FIND sticker on his sign; then his eyes go to Don | BENNY "He already found me." | `v6.benny(11)`, then faces 03/04 in `characters/new_faces_library/benny/` |
| 4 | 1.4 | Vale turns to Don, palm open wide | VALE "Be my guest." | `v6.inv`, body changed to `vale_welcome` (same sheet, cell 3) |
| 5 | 3.0 | Split, once. Above: Ruby paints her lips, phone at her ear. Below: Vale in the studio. She nods and never stops painting (his) | VALE "Ruby. A hundred a word?" RUBY "Mm-hm." | `wom_star_cut_v2.py` `paints`, `vale`, `cutout`; the podcast plate behind Vale |
| 6 | 1.7 | Two-shot. Vale presses the button. The blank meter flips to $100 PER WORD, $0 | VALE "Tell me everything." | `v4` 5; blank meter: code |
| 7 | 1.9 | Don, glowing; one click a word: $100, $200, $300 | DON "UptimeZ finds everyone!" | `v4` 6 |
| 8 | 2.9 | Three jump cuts of Don talking, digits racing to $12,600; Vale already has the phone | VALE "Twelve-six." … "In one minute." | `v4` 7; Don `calm`, `worry`, `point` |
| 9 | 1.4 | Ruby, full frame: her hand jerks, lipstick across her cheek, eyes wide. She has not noticed | | `ruby_lipstick.lipstick(0→1)` |
| 10 | 1.6 | Don sees the number | DON "I'm paying?!" ($12,800) | `v4` 9 |
| 11 | 0.9 | Same take, camera slides to Vale | VALE "Who is?" | `v4` 10 |
| 12 | 1.6 | Don: panic turns to pride | DON "My dad!" ($13,000) | `v4` 11 |
| 13 | 2.1 | Father's room, the podcast on his TV (his) | FATHER "What am I paying for?" | `v4.room("12")` |
| 14 | 1.6 | The TV answers. Father's lids sink a little | DON, on TV: "And another thing!" ($13,300) | `v4` 13 |
| 15 | 1.9 | Closer: Father, folded hands, the bill $100 PER WORD, his phone lit | FATHER "How much for silence?" | `v5.room`, new crop |
| 16 | 1.8 | Vale, phone, crooked smile; the meter turns: SILENCE FEE $26,600 | VALE "Silence?" … "Double." | `v5.fee` |
| 17 | 2.0 | PAID. Vale presses the button; the lamp dies, all sound stops. Don goes on, mouth moving, unheard. Push in on the finger | | `v5.end` |

**Trims:** no board picture is thrown away. 10–11 become one take; 8, the only place where time passes, is compressed instead of explained. Gone: "I was on TV!" (already replaced in v6, script line 66) and the bubble in 17 (OFF AIR and a moving mouth say it).
**If the takes run past 32 s:** first 11 inside 10, then 13 to 1.8.

**Different from "A Star for You":**

| | A Star for You (27.8 s) | Be My Guest |
|---|---|---|
| Engine | one long call, 6 lines | a number that never stops |
| Split | both speak | once; Ruby cannot speak |
| Second contact | none | no split: two full frames, his number, her cheek |
| Rhythm | fast ad, still call, one CUT | a click per word, faster and faster, then dead silence |
| Place | his flat, grey, evening | red kiosk, purple studio, crimson room |
| Ruby's end | ON AIR smile | a smeared face |

Leave out of this film: the ON AIR lamp on her wall, "Obviously.", the editing machine.

## 4. Continuity: contradictions and fixes
1. **Place.** Script line 5 says E03 → E04 and that Don has not sold yet; line 69 says after E04. **After E04 wins** (Benny is his).
2. **The meter is under the app's text.** Measured: in `v4`'s wide crop it sits at y 1458–1713, in the close one at 1274–1574; the limit is 1440. Crops as (x, y, width): two-shot `(0, 423, 1000)`, Vale `(60, 626, 848)`, Don `(232, 626, 848)`. The meter then ends at 1439–1440; the dark floor is extended by code. Recheck bubbles and the button zone.
3. **Same fault:** Father's bill and phone (y about 1812), and the kiosk counter. 15: crop about `(90, 650, 900)`. Kiosk: `(0, 414, 1000)`.
4. **The rate is on the meter before Vale asks for it** (`v4` picture 3). Fix: blank until 6.
5. **"An hour later" is wrong** (script lines 48, 59): $12,600 is 126 words, under a minute at 2.6 words a second. No clock, no hour; the line is "In one minute.".
6. **"Twelve thousand."** (`v4` 7) is superseded by "Twelve-six." (script line 59). Locked: "Twelve-six."
7. ***Golden Lion*** needs a bill Don never paid (STORYLINE line 216, E10's rope). This one is PAID on screen, so it is another bill. In its shot 3a Father now nods to a man he already knows.
8. **Names.** "MR. VALE" on Father's phone becomes the gold lips from Vale's shelf. "DON" on the studio card stays: it is his show's own card, not a name card.
9. **D81, no badges:** Father's picture has a dark tag on the lapel. Paint it out.
10. **Ledger.** S1 is safe: nobody searches here, and Vale does not get Benny's joke. S5: Father pays for quiet, not out of pity (that starts in E09). S13: no cash is shown.

## 5. Assets
**Have:** everything in the table; the theme `location-pack/vale/music/vale_podcast_theme.mp3`.

**Motion that does not exist yet**

| What | Cheapest honest way |
|---|---|
| Don's hand | There are four stills and no in-between. Never show it rising: every change of pose falls on a cut. In 1, 7, 12 and 17 the finger is already up; his whole cut-out nods and leans a few degrees. No code hand |
| Don's mouth | Mouth shapes from E02's `e02_lips.py` (row `don`) fit the studio key behind `calm`. `point`, `shock` and `worry` need their mouth place measured once. Code |
| Father's lids | E02's `e02_lips.blink` already does this on his other picture (`father_k4`). Add the eyes of `split/gemini/father_hands_gemini_F1.jpg`: about (481, 1144) and (597, 1144) at 1080 wide. Two states: a third lower, and a blink. Brows still |
| Ruby's jerk | `lipstick(smear)` is already a dial: 0 → 1 in 4 frames, a camera jolt, a 0.9 s hold. First clean the joins at the neck and tool, and try a middle value as a still |
| The bagel's flip | Code: six frames, an arc and a squash |

**Gemini:** nothing is needed for A in section 7. For B, one sheet: script lines 38–40, already 2 attachments.

**Voices** (dry; none of these lines is recorded yet)

| Who | Voice | Lines |
|---|---|---|
| Vale | `bm_george`, en-gb (his) | You need an ad. / Be my guest. / Ruby. A hundred a word? / Tell me everything. / Twelve-six. In one minute. / Who is? / Silence? Double. |
| Don | `am_onyx` | UptimeZ finds everyone! / I'm paying?! / My dad! / And another thing! |
| Father | voice B, `src/dh_voices.py`: `am_onyx` + 45 % `bm_george`, 0.84, −3 semitones (his) | What am I paying for? / How much for silence? |
| Ruby | `af_sarah` (his) | Mm-hm. (the nod carries it if the take is bad) |
| Benny | **C, `im_nicola`**, en-us, 1.0 (his, 24 Dec 09:46) | He already found me. |

The three are free of the main cast and of Otto (`am_puck`) and Cain (`am_michael`). `bm_fable` was heard and not picked for Vale and Otto.

## 6. Risks
1. **Nobody links the number to the words.** Test: stills 6, 7, 8 and 10 without sound to two fresh viewers: "What makes the number grow?" If they miss it, 7 gets one bubble per word.
2. **Don reads as a cardboard cut-out**, because his hand never travels. Test: animate only 7 and 12 (3.5 s) before anything else. If it fails, order B.

## 7. Decisions for Tomas
1. **The call.** **A:** split once, then two full frames. **B:** split both times, like "A Star for You". Recommended A: the smear gets the whole screen.
2. **Don's hand.** **A:** no order, every change on a cut. **B:** one Gemini sheet, the hand on its way up. Recommended A, B only if the 3.5 s test fails: nothing waits for a picture.
3. **0:01.** **A:** Vale's finger flips the bagel. **B:** the bagel drops in from above. Recommended A: the viewer sees who did it, and the hand exists.

Benny's voice: C, `im_nicola` (picked 24 Dec 09:46).

## 8. Effort: M
Blocks the start: his "darom" on the table and lines (Benny's voice is picked). Order: new crops as stills → voices → the 3.5 s Don test → rough cut. The FIND sticker is not drawn in E04 yet: the one drawn here (`v6`) becomes E04's too, or waits for it.
