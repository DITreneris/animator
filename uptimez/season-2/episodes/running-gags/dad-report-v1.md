# Running gag: the Client reports to Dad (v1, 24 Dec 2026, a proposal until Tomas picks)

**Tomas, 24 Dec:** each time the Client finishes a task he goes back to Dad, and there Dad has two gags: one is
always the same, he counts money; the other one changes. Spread it over season 2.

## The rule

- **Where (picked by Tomas, 24 Dec):** Father's table at the club (the locked warm club V1; noir after E12 is open until E12), the left seat by the lamp.
  "Follow the Money" beats 5/6 are the first time (`../inserts/follow-the-money/club/`).
- **Shape, A → TV → B (Tomas 24 Dec: "jungiam per TV", made reusable; 7.2 s at the end of the episode where the Client finished a task):**
  1. **Gag A, the constant (2.2 s):** Dad does not look up. He counts banknotes (`bloopers/dad_money/sheet_v1.jpg`, 16 cells).
     The Client, in the left seat, says one line about the task, the length of "He was polite." (pause) "Very polite."
  2. **Zoom in to the club TV (0.6 s).**
  3. **The TV gag (1.8 s):** the screen, full frame, shows what really happened (an ad, Ruby's show, the podcast, the news).
  4. **Zoom out (0.6 s).** The cut-free move hides Dad's change of pose.
  5. **Gag B, the variant (2.0 s, the wide shot held on his answer):** he answers with one prop from his personal sheet (canon
     `pic_hands/father_gemini/library_v1/father_library_C_personal.png`). The prop is his whole answer.
- **The tool:** `dad_report_tv.py` (`find_screen`, `zoom_frame`, `report`). Per episode it needs three things: club A, club B
  (same plate, Client from one Gemini take, Father from the sheets) and the TV clip as 1080x1920 frames. The club plate is
  rendered with the clip's first frame on its TV (pillarboxed, as `inserts/follow-the-money/office/tv_still_cain.png`);
  the zoom swaps in the full-size clip, fades the glass sheen as the screen fills the frame, and lands exactly on it.
  The TV keeps playing through both moves and stays on its last frame in B. Example: `inserts/follow-the-money/club/ftm_report_strip_v1.py`.
- **Gag A grows:** the stack is thicker each time (a second band, then two stacks, then the bag on the bench).
  In E18 it pays off: he counts, and the last note is the receipt "PAID: DAD" (the money thread's payoff, D105).
- **Every B prop is a cell that already exists**, so a report beat is code over the plate plus one Gemini order
  for the Client in the left seat. Hands: Father's from the Gemini sheets only (HANDS.md step 0).
- Lines stay proposals until Tomas picks them. Dad says at most one word.

## The season (Claude's draft)

| When | The Client's task, done | The Client's line (proposal) | On the TV (proposal) | Gag B: Dad's answer | C cell |
|---|---|---|---|---|---|
| after E03 · *Follow the Money* | gave the bag to Cain behind the poster | "He was polite." (pause) "Very polite." | the Vote for Cain ad: the handshake, "On fire, for you." (built) | **"Good."**, raises the wine glass (picked 24 Dec) | row 0, cell 2 |
| E04 *The First Contract* | signed blind, sent Don on: "Sell him." | "He's selling." | Ruby's show: Benny's kiosk, nobody stops | sips his espresso, saucer in the other hand, without a word | row 0, cell 0 → 1 |
| E06 *Same Again* | the second sale's handshake | "Same again." | the Cain ad again: Suzan's handshake counter goes up | flips a gold coin, catches it, keeps counting | row 3, cell 2 |
| E09 *Popular* | signed the whole stack without reading | "I signed everything." | Zoe's TikTok: 0 views | takes off his glasses, polishes them, puts them back (he does not need to read either) | row 0, cell 3; row 1, cell 0 |
| E10 *Pity* | handed Don the club's keys for Father | "He has the keys." | Ruby live from the club's door | checks his pocket watch: right on time | row 3, cell 0 |
| E13 *Fight Night* | won the first fight | "He fell." | the fight replay: the robot falls | a red rose, laid on the table for the loser | row 2, cell 0 |
| E14 *Replaced* | heard "any mechanic" and stayed calm | "I didn't hit anyone." | Mr. Vale's podcast: "any mechanic" | **variant B, out through the glass** (picked 24 Dec): the news shrinks into his wine, "Good." in the push-in | wine glass (row 0, cell 2) |
| E15 *Signed* | signed the fight contract live | "Signed." | the live signing on Ruby's show | the gift box, pushed across the table | row 3, cell 3 |
| E16 *All In* | Don bet Father's car | "He bet your car." | Ruby's show: Father's car on the lot | puts the hat on, tips it: he is leaving | row 1, cell 3 |
| E17 *The House Loses* | won the big fight | "We won." | breaking news: the house loses | takes his umbrella: the storm is coming (the cell holds it closed) | row 3, cell 1 |
| E18 *Approved* | (arrested on air: no report) | none | the TV is off | the payoff: Dad alone, counting; the last note is the receipt | dad_money + a receipt prop |

## Open (for Tomas)

1. ~~Where~~: closed, Father's table at the club (Tomas 24 Dec).
2. Which episodes keep a report beat (the load rule: one beat of 7.2 s with the TV, no beat of its own where an episode is L).
3. The variants, the TV pictures and the lines above, one by one.
4. The coffee with a banknote for a tea bag (Payday POV) is not in the table; it could replace any row.

## Variant B: out through the glass (24 Dec, Tomas: "an alternative with all the first one's strengths, for a part after E10; use the wine shots")

A → TV → **glass** → "Good." → wide, 8.5 s. In the same way as variant A: the constant (Dad counts), the club TV carries the gag,
one plate, the pose change hidden, all code over Gemini takes (`dad_report_tv.py`, `lens=LENS_WINE`).
What is new: the camera does not come back out of the TV. The news shrinks into the wine in Dad's raised glass
(close-up, the picture swollen and red while small), stays a ghost in the wine for a beat on his eye, then a push-in
medium for his word and a pull back to the wide. Dad has, literally, swallowed the news.

| Part | s | Picture |
|---|---|---|
| A | 2.2 | wide, counting, the Client's line |
| zoom in | 0.6 | into the club TV |
| TV | 1.8 | the gag, full frame |
| out into the glass | 0.6 | the picture shrinks into the wine (close-up `club/closeups/cu_father_glass_hand_open`) |
| CU | 0.5 | the glass and his eye; the news a ghost in the wine |
| "Good." | 0.8 | push-in ×1.26 (`push126_father_open` → `_oo`) |
| pull | 0.5 | push-in → wide, one camera move |
| B | 1.5 | the wide held: glass, stack, guard |

**Where: E14 (picked by Tomas, 24 Dec: "Perfect, sita desim E14").** The rest stays a proposal: from E13 on, the noir club (after E12), when the reports turn darker (E13 "He fell.", E14,
E16 "He bet your car.") and Dad's answer is always the glass: variant A keeps the props (espresso, coin, watch...)
for E04-E10, variant B is the noir half of the season. Prototype: `inserts/follow-the-money/club/ftm_report_glass_v1.py`
(made with the FtM warm-club takes). Noir for the club after E12: **open, decided when E12 comes up** (Tomas 24 Dec: "maybe no noir"; "not deciding yet").
If warm, the FtM plate and its Gemini takes (FTM-11/12 and the close-ups) carry over to E14 as they are.
