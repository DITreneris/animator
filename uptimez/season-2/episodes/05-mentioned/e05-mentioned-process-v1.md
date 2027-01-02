# E05 *Mentioned*: working process v1 (23 Dec 2026, evening)

> **History (2 Jan 2027):** this page describes draft v3 (28 s) on `uptimez-s2-e05`. The released film is master v12 (26 s): [`e05-mentioned-release-v1.md`](e05-mentioned-release-v1.md).

Governs E05 from moving draft v3 to the release. Built on `series/production-process-v2.md` and E02's process as it was really run.
Text of record: `e05-mentioned-script-v1.md` (words, all picked) and §1 below (shots and times as built; they replace the script's table).
Branch `uptimez-s2-e05`. Last pushed commit `6295c837` (draft v1); everything after it is local and waits for Tomas's word.

## 1. The film as it stands (draft v3, 28.0 s, 720×1280, 24 fps, 12 drawings a second)

| # | s | Shot | What it is for | Line |
|---|---|---|---|---|
| 1 | 0–1.2 | Pam's desk, three mugs fall and break (Runway take `4362c2a9`), Pam still | the 0:01 joke; the loop's effect | |
| **1b** | 1.2–2.7 | Dr. Otto's surgery: he tries his drill (DRRR); Ruby's TV replays the blast, his ceiling drops on his head in the same instant; he looks at the TV, not at the drill, and runs out | **why he comes** (Tomas, 23 Dec) | TV: EXPLOSION AT UPTIMEZ |
| 2 | 2.7–3.9 | the hall, he storms in, plaster on his head; Don sees a customer | the misunderstanding | |
| 3 | 3.9–5.7 | the phone over his face | why he buys | 0 RESULTS |
| 4 | 5.7–7.4 | two-shot, open palm | the pitch | "Want to be found?" |
| 5 | 7.4–8.4 | the FIND sticker | sold | FIND |
| 6, 6b | 8.4–10.7 | the robot stamps; from above, the box stays empty | the product does nothing | MENTIONS 0 |
| 7a, 7 | 10.7–12.6 | the stamp on Don's forehead; dizzy | it works on the seller | MENTIONED |
| 8a, 8, 8b | 12.6–16.5 | Pam 0 → 1; Don in love; the robot | Pam makes him visible | "Mentioned: Don." |
| 9 | 16.5–17.3 | the robot reads the blank page | first to go if it runs long | |
| 10a–d | 17.3–23.8 | the recording of the bag | the season's question | "Any more?" / "Great lighting." / "Recipient: unknown." |
| 12a, 12b | 23.8–25.9 | Otto, the TV, his sticker | the customer is happy with nothing | TV: UPTIMEZ: FIRST MENTION |
| 11, 12c | 25.9–28 | Don stamps again; the ceiling | cause and effect, back to the mugs | |

**Protected:** 1, 1b, 7a, 8a, 10a–d, and the join 11 → 12c → 1.

## 2. Open faults, with the evidence

| # | Fault | Evidence | Close |
|---|---|---|---|
| P1 | **The crack is born twice.** *Word of Mouth* #1 ends with Otto's ceiling falling and leaves crack 1 "because E05 starts from it"; in E05 1b the ceiling is whole and the first crack comes at the end | branch `uptimez-s2-wom-00`, `scripts/wom-01-otto-script-v4.md` | crack 1 is there from 1b (small), and 12c makes it grow. The film still works alone |
| P2 | **The contract has no guarantee seal.** Tomas picked it for every contract (23 Dec): for Otto, the tooth and the FOUND magnifier | branch `uptimez-s2-act-1`, `split/s2_guarantee_seal.py`, client `dentist` | take the module, seal in 6, 6b, 9. In 6b the seal must not fill the empty box |
| P3 | The blast is old news by E05 (E01: "Yesterday, UptimeZ exploded.") | E01's picked line | **closed (Tomas, 24 Dec):** REPLAY on the TV. **Dr. Otto does not know that his own drill brings the ceiling down** (*Word of Mouth* #1). The report is being repeated just as it falls, so he blames UptimeZ. 1b shows the drill first |
| P4 | "He ran up from downstairs" is not shown, only a run out and a run in | draft v3 | the mute test decides (question 2). If 2 of 3 miss it: 0.5 s at the lift, from the building set |
| P5 | Don's mouth is three shapes by loudness; nobody blinks | `mouth()` in `e05_rough_v1.py` | stage 3 |
| P6 | Shot 1 is a 720p take; at 1080 it would be softer than its neighbours | the clip's size | keep our own 1080 key (Pam, wall, desk) and take only the mugs, shards and coffee from the clip |
| P7 | 6b now lasts 1.2 s (was 1.7): the empty box may be missed | draft v3 | mute test, question 5 |
| P8 | The mix has been measured, never heard by Claude; the smash and the blast are synthesised | −15.9 LUFS, −1.3 dBFS | Tomas listens; only what he names changes |

## 3. The stages

**Stop** = work waits for his "tinka". A failed gate goes back one stage.

| Stage | Work | Out | Pass | Stop |
|---|---|---|---|---|
| **1 Continuity** | P1, P2, P3 | 5 stills: 1b, 6, 6b, 9, 12c | the crack grows between 1b and 12c at 270 px; the seal reads as a tooth; the empty box still reads as empty | **S1** stills |
| **2 Reading test** | draft v4 (only the changed shots are drawn again); 3 fresh viewers, no sound, no bubbles | table: beat, read, misread | 4 of 5 beats each; questions in §4 | **S2** v4 and his verdict on tempo and jokes |
| **3 Faces** | Don's lips from phonemes on the painted faces (E02's `e02_lips.py`, `docs/rules-lipsync.md`): 3 lines. Blinks: Don, Pam, Otto, off the lines | 12 fps strips of the three lines | mouth shut on M, P, B; no blink on a joke's frame; faces from the Gemini libraries only | **S3** strips |
| **4 Sound** | his notes on the smash, blast, stamp and music, in one batch; the last picture is reused | draft v5 | each named effect at least 6 dB over the music under it; −14 to −16 LUFS, peak under −1 dBTP | with S5 |
| **5 Gates** | speech gate on every bubble frame, hands against the Gemini sheets, continuity between drawings, the seam, dead zones | gate report | every fault fixed before he sees it | |
| **6 Master** | 1080×1920 as E02 (P6 first); frame-by-frame comparison with the 720 draft | `E05_Mentioned_1080_v1.mp4` (not in git) | frame count, colour tags, loudness of the final AAC | **S5** film |
| **7 Cover** | `/cover`: three versions, each one emotion and one object | cover + phone-size sheet | reads at 120 px beside E01's and E02's covers | **S6** pick |
| **8 Close** | release note, lessons, gemini-arms check sheet redrawn, E05 row in the season sheet; commit; main merged into the branch (53 commits ahead, 2 files touched on both sides: `season-2-concept-v4.md`, `secrets-ledger-v1.md`) | branch, then a PR | the film rebuilds from a clean checkout | his "commit" / "suliek" |

## 4. The reading test: questions after the open retelling

1. Why is the man in blue angry?  2. Where did he come from?  3. Why does he stop being angry?
4. Who got what he paid for?  5. What did the stamp do to the paper, and to the bald man?
6. Who changed the 0 to 1?  7. What did the robot show him, and what do you want to know now?  8. Does the end lead back to the start?

Pass for 1: 3 of 3. It was the note that opened this round.

## 5. What E05 changes in the way we work

| Rule | From |
|---|---|
| **Why did he come?** Everyone who enters gets a cause the viewer has seen, in the shot before. Written per character in the script, asked first in the mute test | Otto was angry for two drafts and nobody was told why. The first mute test did not ask |
| **The neighbours are checked before a story fact changes:** the film before, the film after and the spin-off, on their own branches, not only main | the crack (P1), the seal (P2) |
| **Search the repo before drawing a prop** (mugs, shards, footage) | hand-drawn mugs rejected; The Big Bang's 16 blast drawings gave 1b its TV for free |
| **A Runway take is footage, not timing.** It broke the mugs at 1.25 s, not at the 0.4 s asked. The cut picks the drawings, and the take must hold every drawing of the hit | shot 1 |
| **A Runway key is made only from our rigs, and he approves the key before the price** | 128 credits, one take |
| **The clip comes through Tomas:** this workspace cannot download from Runway's file host | 23 Dec |

## 6. Ledger

| Date | Thing | Version | Change | Asked by | Budget |
|---|---|---|---|---|---|
| 22–23 Dec | concept | v4 | | | 4 of 3: over, from his picks D88–D94 |
| 23 Dec | script | v1 | words all picked | Tomas | 1 of 4 |
| 23 Dec | voices | 5 takes | approved | Tomas | |
| 23 Dec | board | v2 | hands from Gemini; the outside audit's fixes | Tomas | 2 of 3 |
| 23 Dec | mute test | 1 | board v2, three viewers; Pam's 0 → 1 read 0 of 3, fixed, not tested again | | |
| 23 Dec | draft | v1 | whole film moves | "proceed" | |
| 23 Dec | Runway | 1 take | mugs, 128 credits, about 1752 left | "leisk" | |
| 23 Dec | draft | v2 | the smash; shards stay on the desk | Tomas | |
| 23 Dec | draft | v3 | 1b: why Otto comes | Tomas | 3 of 5 |

| 24 Dec | stage 1 stills | v1 | the drill (Gemini cell 15's hand, its syringe redrawn), REPLAY, the small crack from the start, the tooth seal | Tomas | waits for S1 |
| 24 Dec | stage 1 stills | v2 | an outside audit of five stills (7.5): plaster in slabs out of the crack, he drops the drill and ducks, he grins at the end | "tobulina" | approved |
| 24 Dec | draft | v4 | the stills above in motion | "tinka" | 4 of 5 |
| 24 Dec | mute test | 2 | three viewers on v4: `e05-mute-test-v4.md`; why he is angry 3/3, that his own drill does it 0/3 | | |
| 24 Dec | draft | v5 | the crack runs on while he drills; angry until the 0; the lobby and the lift (1c); proud of the sticker before the last blow; lips from phonemes, blinks | "proceed" | **5 of 5** |

The drafts are spent. Next: his word on v5, then the gates and the 1080 master. A sixth draft needs its reason written here first.

**Times of draft v5** (they replace §1's): 1 0 · 1b 1.2 · **1c 3.1 (DENTIST, the lift, 1 to 6)** · 2 3.75 · 3 4.85 · 4 6.5 · 5 8.2 · 6 9.2 · 6b 10.3 · 7a 11.5 · 7 12.4 · 8a 13.4 · 8 14.6 · 8b 15.5 · 9 17.1 · 10a 17.75 ·
10b 18.85 · 10c 20.65 · 10d 22.25 · 12a 23.8 · 12b 24.9 · 11 25.9 · 12c 26.5 · end 28.0. Closed: P1, P2, P3, P4 (the lift), P5. Not tested again: whether the drill now reads as the cause.

## 7. Draft v6: why a sixth (24 Dec)

Tomas, 10:07: the story is tangled, it is cut like a Ruby TV report and needs another beat. Measured on v5: 23 shots, 1.2 s each on average, the first word at 6.8 s, three jokes with three mechanisms. All three mute viewers
called the recording "a different story". **His pick, A:** E05 stays an office story, one thread (*Don sells visibility; only he becomes visible*); shots 9 and 10a-d leave for a short of their own, straight after E05.
The time goes to pauses: want, try, silence, reaction.

| # | s | Shot | Change |
|---|---|---|---|
| 1 | 0 | the mugs | |
| 1b | 1.2 | the drill, the ceiling | |
| 1c | 3.1 | the lift | 0.65 to 0.8 |
| 2 | 3.9 | he storms in | +0.2 |
| 3 | 5.2 | 0 RESULTS | +0.55: he takes the 0 in |
| 4 | 7.4 | "Want to be found?" | +0.2 |
| 5 | 9.3 | the sticker | +0.2 |
| 6 | 10.5 | the robot stamps | |
| 6b | 11.7 | the empty box | +0.4 |
| **6c** | 13.3 | **new:** the robot holds the page up, proud; Don looks down at the box; nobody says anything | replaces 9 |
| **7s** | 14.6 | **new:** Don alone, looks at the stamp in his hand | |
| 7a | 15.7 | he hits his own forehead | |
| 7 | 16.6 | dizzy | +0.2 |
| **8p** | 17.8 | **new:** Pam looks at his forehead, then at the 0 | |
| 8a | 18.7 | she makes it 1, one blink | |
| 8, 8b | 19.9 | in love; "Mentioned: Don." | |
| 12a, 12b | 22.5 | Otto and his sticker | +0.3 |
| 11 | 24.9 | Don stamps again | +0.5 |
| 12c | 26.0 | the ceiling, the grin | +0.5, end 28.0 |

18 of the 21 shots already exist or change only in length; three are new. Mean shot 1.22 to 1.33 s; the first word moves from 6.8 to about 7.7 s (the cost of this version). The recording: its lines, voices and pictures are done (v5, 17.75-23.8). **Season plan to change on his word:** where Don sees the recording (E05 to the short), `secrets-ledger-v1.md`, `gags/money-thread-v1.md`.

**Draft v6 rendered (24 Dec, his "Taisom").** 336 drawings, 672 frames, -16.6 LUFS, -1.9 dBFS peak. Music and effects stop from the lifted stamp to the slap (about 12.5 to 15.5 s): the pause is silent on purpose, to be judged by ear. The recording's shots (9, 10a-d), its lines and sounds are out of `e05_rough_v1.py`; they live in commit `983e82b2` for the short of its own. Next: his notes, then a mute re-test (is the drill read as the cause, does the one thread read), then the gates.

## 8. Draft v7: the turn (24 Dec, his idea at 11:16, his picks "visi a" at 11:26)

Dr. Otto storms in to complain, sees the hall TV replaying E02's interview (DON · RISEN) and the same Don under it: his eyes light up and he flatters. Don sells: his problem is that nobody finds him; with FIND he will be like Don.
The end pays it off: the ceiling comes down on a man who bought "be like me", and he grins.

- Lines: Otto "You're Don!" (`am_puck`, his voice A of 23 Dec), Don "Your problem? Nobody finds you." / "Buy FIND. Be like me." The season pitch "Want to be found?" is not in E05 any more.
- Benny (E04) stays the first contract; Dr. Otto is the first who buys because of Don's fame. E04 unchanged.
- Shots: 2 and 2t (hall TV, `src_img/tv_don_risen_replay.png`, E02's broadcast frame tagged REPLAY), 2e (faces 49-51 = 43's shining eyes on 08, 07, 09: `STAR`), 2f, 3 (the 0 comes on "Nobody"), 4.
- 30 s = 15 bars, 360 drawings, 720 frames, -16.5 LUFS, -2.1 dBFS. First word at 6.4 s (v6: 7.7).
- Open: Whisper hears "You're done" 6/6 in every take of "You're Don!" and "By find" for "Buy FIND": to be judged by ear. Then the mute re-test, the gates.

## 9. Master 1080 v1 (24 Dec, his "daryk")

`E05_MASTER=1`: 1080x1920, 30 fps, 15 drawings a second, 450 drawings, 900 frames, BT.709, -16.0 LUFS, -1.4 dBFS. Loop gate PASS (15 bars). Shot 1: Pam, the desk and the room are our own drawing at full size (`smash`, `desk`), only the mugs, the pieces and the coffee come from the 720p take.
Mute test: `e05-mute-test-v7.md`. Not run: the mouth and hand gates; the sound has not been heard by the maker. Left to do on his word: cover, release notes, commit, push.

## 10. After master v1 (24 Dec, 11:53): too many stamps, shorten

Tomas: a bit too many stamps, show part of it through screens; then "sutrumpinam, o kitus kadrus perkeliam i reusable kitai serijai". Cut shots: `../../reusable/e05-cut-shots/`.
New cut, 26 s = 13 bars (waits for his "tinka" on the TV still): 6 at 12.9 | 6b 14.1 | 7s 15.3 (0.6) | 7a 15.9 | 7 16.8 (0.8) | 8p 17.6 | 8a 18.5 | 8 19.7 | 8b 20.6 | 12a 22.3 | 12c 23.8, end 26.0.
6c out. 11 and 12b out: Don's second blow plays LIVE on Dr. Otto's TV in 12, and the ceiling falls in the same picture.

## 11. Master 1080 v2, 26 s, and the dead zones (24 Dec, his "Perziurek visus kadrus nuo dead zone")

Zones (540x960): top 0-96, button rail x > 470 at y 380-860, bottom y > 720. Every shot looked at under them; the whole film again after the fixes (49 frames).

| Shot | Was | Now |
|---|---|---|
| 1b | DRRR ran under the buttons; the crack touched the top bar | DRRR inside, the room 20 px lower |
| 2f, 4 | half of Otto's face under the rail | camera 3.0 to 2.6, he stands further in |
| 3 | his shock hidden by the phone and the rail; the line near the top bar | phone 14 % smaller and left, his face beside it, the line lower |
| 5, 12 | the FIND sticker in the caption zone | higher on his chest; Otto larger in 12 |
| 8p, 8a | MENTIONS under the rail | camera 15 units right |
| 8b | the robot's mouth in the caption zone, its bubble under the rail | the robot stands further back, the bubble left |

Left on purpose: the blue mug (1) and Pam's mug (6) are partly under the rail, nothing depends on them; TV frames' top edge is under the top bar, their words are not; in 12 the sticker's lower edge is at the line.
Loop gate PASS, 780 frames, -16.0 LUFS, -1.4 dBFS.

## 12. Better animation (/grill-me, 24 Dec; "Proceed" 12:45)

v2 measured: 28 % of drawings stand still; stillest 2t (84 %), 8b (76 %), 8p (61 %): only faces changed. Five picks, all A: bodies act, no Runway | 2t-2e the fists melt (TV, man, TV; then palms) | 7 the blow flat on his forehead, wind-up, hold, the stamp peels off the word, he reels |
the end: a third blow, on Dr. Otto's TV only, throws shot 1's mugs | 8b Don rises, sways, sighs; the robot turns, says it, freezes. Pam stays still on purpose.
Code: `S.whack` (the hand is Don's own Gemini fist, signing sheet; no new hand), `S.act`, `take`, `put`. Pose sheet first; no render before his word.

**Master v3 (24 Dec, "Proceed" 13:10).** Still drawings 28 % to 9 % (2t 84 to 7, 8b 76 to 0; 8p 61, 8a 41 and 6b 41 stay: Pam's calm, the empty box). Dead zones looked at again: same as v2. Loop gate PASS, -16.2 LUFS, -1.8 dBFS. The last blow's sound runs over the seam into shot 1 (`add` wraps; the limiter runs on three copies, the middle one is kept).
Reads the lines in the mix except "You're Don!", heard as "done". Not run: the mute test on v2/v3, the mouth and hand gates.

**Master v4 (24 Dec, his "A" 14:02).** Otto's line is "You're Don! From TV!" (1.41 s; the mix reads "You're Don, from TV" 3/3). 2f 1.1 to 1.6 s, taken from 5, 6, 6b and 8p; still 26 s. Loop gate PASS, -16.2 LUFS, -2.0 dBFS. Covers v1: `covers/`, A BE LIKE ME. (recommended), B NOBODY FINDS YOU., C MENTIONED.; his pick open.

## 13. Master v5: the opening talks (24 Dec)

Tomas, 18:59: nobody speaks until when, nothing is clear. First word was at 6.4 s, five places before it. He kept the mugs first (19:06, "B") and took both new lines (19:35, "tinka").
Now: 0.08 Ruby over the mugs "Yesterday, UptimeZ exploded." (E01's take, copied to `voices/1_ruby.wav`), ends on her own picture on his TV | 2.4 Otto "UptimeZ!" | 4.4 "You broke my ceiling!" | 7.3 "You're Don! From TV!".
0.9 s for it taken from 6b, 7, 8p, 8a, 8, 8b and 12; still 26 s. Loop gate PASS, -16.2 LUFS, -2.3 dBFS; lines read back 3/3 except "Buy FIND" (heard as "Bye"). Dead zones looked at on 56 frames.
AI viewers are not cold here (their context holds notes on this film): the next test should be a person.

## 14. After v5: three notes and a grill (24 Dec, evening)

Notes: 0:05 Otto covers Don; 0:15 the robot's hand walks alone (hands page: the owner is in the frame); 0:20 the mention needs Ruby.
Drawn, waiting for his "tinka": Otto passes behind Don and stops at the right, the tail tucked behind his head (no such row in rules-bubbles yet); the robot stamps at the desk, then holds the empty page (reusable shot 9, camera (258, 392, 4.5)).
Grill, all A: (1) the mention opens the money thread; (2) the club's lion on the band, Don never notices; (3) "Don." ... "And now, the weather."; (4) 26 s stays: 8p and 8 go to reusable, about 0.9 s more from the blow and the ending.
Ruby: library R04, the bundle of `props/bag_sheet_v3.py` with the full lion, standing on her palm (`e05_ruby_money_v1.py`, then `e05_ruby_paid_v1.py`; both still write to /tmp/rw/n). The TVs' FIRST MENTION becomes PAID MENTION.
To write into the season plan when E05 closes: mention 1 was bought, the rest up to 1,000 are Pam (E07).

Tomas, 21:05: the hand and the money read as separate. Cause: R04 was painted empty and the bundle stood behind it, no finger touches it (hands page: held = fingers on its front). Grill, all A: (1) she grips the bottom third in her fist, the lion above the fingers; (2) the bundle DROPS into her hand from above, the arm dips, the fingers shut, then "Don." (like a slot machine; who threw it is not shown); (3) two Gemini paints (grip, impact) on our work frame, the drop and the dip timed by us, her face and lips ours. Order: Ruby_pinigai_Gemini.txt.

21:29, three Gemini grips from Tomas (`src_img/ruby_paid/grip_0..2`: squeezed, settled, rigid). They sit on our frame to the pixel, so the IMPACT paint is not needed: the empty hand (R04) catches, then rigid at 13 deg down, squeezed at 9, up at -2, settled at 2, the arm turned about the elbow (`e05_ruby_drop_v1.py`). Voices: "And now, the weather." 6/6; "Don." reads Don/Dawn/Done, the caption carries it.

21:32, a fourth grip (`grip_3`, crushed, the notes fanned out): the hardest squeeze. v6 wired in the film's code, not rendered: 6b is the robot with the page, R 17.95-20.5 (`e05_ruby_paid_v1.py`), 8a, 8b, 12 from 22.95; 7 is 1.85 s, WHACK .85, BLOW .80, AGAIN 2.85; 8p and 8 out of the cut (still in `draw`). Every fifth drawing looked at.

Master v6 rendered 22:03 on his "proceed": 390 drawings, loop gate PASS, -16.0 LUFS, -2.4 dBFS, 780 frames; lines read back right except "Buy FIND" (Bye-bye) and "Don." (Dawn/Don). Changed spans looked at in the encoded file. Open: his note on v6, a test with one person who knows nothing, the cover pick, then commit.

## 15. Lip sync (25 Dec, 06:06: "need to sync lips")

Causes on v6: Otto had three whole faces picked by loudness (no closed lips on b, m, p; a shout on every sound); Don's and the robot's sounds were spread evenly over the line, over its pauses; Ruby on Otto's TV never moved while her line ran; Don's mouth was too small for his head.
Now: `e05_align.py` reads Kokoro's own sound durations (second output of the model) and lays them on each take by the loudness curve (fit 0.99-1.00, the robot 0.87) -> `voices/phones.json`; `visemes()` gives one mouth per drawing, 2 frames ahead, every m, b, p, f, v its own drawing. Otto: the Day One mouths on his shut face, his painted shout only on a loud A. Ruby speaks on the TV (`news(i, say)`). Don's mouth 1.6x. Ruby's speaking mouths redrawn without a stray gloss dash.
109 drawings change (18-339), drawn in 1080; the video waits for his word. "3_don" is said over the phone insert, no face in the frame.

06:22-06:41, Tomas: Don's mouth lower, or the eyes and brows up, "something is wrong with the face". Measured: the two heavy-lidded faces (75, 81) are painted squeezed against his others. `calm()`: eyes and brows up .12 of the head's radius, the mouth down .13; the library files unchanged. His "ok" 06:41. Seen in 2f, 4 and 5.
Master v7 rendered: 134 drawings differ from v6, loop gate PASS, -16.0 LUFS, 780 frames, the file against the drawings 38 dB or better.

## 16. The sale rewritten (25 Dec, 07:10, his lines; "A" 07:11)

"You have a problem." (pause: Otto looks up at the plaster) "Nobody finds you." / "Get FIND." (pause: he gets it) "Like me." Four takes (3a, 3b, 4a, 4c), each placed on its own. "Get FIND" reads "get fined" 6/6: find and fined are the same sound; the bubble carries it.
Cuts moved, still 26 s: 2f 7.0, 3 8.6, 4 11.35, 5 13.35, 6 14.25, 6b 15.3; NOB 1.42. 5 is .9 s (was 1.05), 6b .8 (was .9). Drawings 94-243 are in 1080 in /tmp/rw/v8; the film waits for his word. Cover A's "BE LIKE ME." needs his pick again ("LIKE ME.").

Master v8 (25 Dec, his "ok"): drawings 94-243 new, the rest from v7 (eight drawings beside the range redrawn as a control: identical). Loop gate PASS, 780 frames, -16.0 LUFS, -2.4 dBFS. Speech check: every line right except "Get FIND" (get fined) and "Don" (Dawn).

## 17. TV, dead zones, motion (25 Dec, 07:22, his ask; stills only, film not rendered)

- `e05_tv_v1.py`: one TV look (red tag, Lilita One strap). Office TV 4.1-6.4: E02's own interview, Don alone, running from u 1.5 (`src_img/tv_replay`, from E02's master); 21.45-26: Ruby with shot R's money and a blink, Don's live forehead.
- Dead zones: hall camera lower (REPLAY tag clear of the top), shot 6 wider (Pam and her mug), sticker up 18 px and Otto up 40 px in shot 12.
- Motion measured on v8 (share of the picture moving, longest near-still): weakest 6b (.40 s), 8a, 4 (.53 s, the pause).

Master v9 (25 Dec, his "proceed"): §17's TVs and framing, plus three motion fixes: `flash` (the blast lights the room, 1.80-2.3), Don leans in on "me" (12.8; a lean, the head cannot tilt alone on this rig), 6b the robot looks at the empty box, blinks (`blink6`), looks up at us. Redrawn 17-54, 60-98, 186-244, 320-390; seven drawings outside checked identical. Loop gate PASS, 780 frames, -16.0 LUFS, -2.4 dBFS; every big step between frames is a cut or an impact.

Cover A v2, LIKE ME. (25 Dec, `cover_e05_v2.py`): the headline follows Don's new line; Don whole in the frame, arms down (a cropped stamp at the edge read as scrap); face, sticker and title clear of the app. B and C stay as v1.

Cover A v2 polished after an outside review (8.4/10; his "darom", 25 Dec): the stamp 18% bigger (`big=`, cover only), Don and Dr. Otto 30 px left (both his eyes off the buttons), title 25 px up. Refused: the red on Don's shirt (canon ketchup), the rubble (the story), the plain wall. The cover is not touched again.

## 18. The TV speaks (25 Dec, 09:42 "neaisku", his pick A 09:56; stills and sound, film not rendered)

v9 moved Don's mouth on the hall TV with no sound under it (5.8-6.6 s): it read as a fault. Now E02's own take, "The robot restored me", runs from 5.60 to 7.02 through a small speaker (`e05_tv_voice_v1.py`, `2t_tv`), with the show's caption inside the screen; Otto looks up because he hears it. The replay is cropped wider so the caption never covers the mouth; Otto's mouth is shut from the cut. Rule: a mouth that moves on a screen has its sound, or it does not move.

Master v10 (25 Dec, his "proceed, gal daugiau emocijos reikia YOU ARE DON?"): §18's TV line, and the recognition replayed. Measured: Otto's old take fell on "Don" (125 to 80 Hz). New "You are... Don?!" / "From TV!" climbs into the name (`e05_otto_lift_v1.py`, pyworld); he is 16% bigger, crouches, jumps on DON, his painted shout holds, the camera pushes in, the name gets its own big bubble (`offcard(big=)`). Cuts: 2t 5.5, 2e 6.3, 2f 6.9, still 26 s. Loop gate PASS, 780 frames, -15.8 LUFS, -2.7 dBFS. "Don" is heard as "done"/"Dawn"; the bubble carries it.

Master v11 (25 Dec, his idea 10:14, his "A" 10:20): Ruby says "We mentioned Don." (was "Don.") at 18.49, .2 s after the money lands, then "And now, the weather." at 19.57. The word goes Ruby (sold), Pam (0 to 1), robot (MENTIONED: DON.). Only drawings 269-307 changed. Caption: `e05_cap_mentioned_v1.py`.

Master v12 (25 Dec, his "Tvarkom"): the crushed bundle's top edge was cut off by our own mask for two drawings (277, 278; 18.47-18.6 s); the mask goes up to y 690. Nothing else changed.
