# E05 *Mentioned*: working process v1 (23 Dec 2026, evening)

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
