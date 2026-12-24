# "Vote for Cain": Mr. Vale's campaign film · v1 (23 Dec 2026)

Tomas, 15:41: "animate this, Vote for Cain campaign, Mike Cain and his wife Suzan Cain, a video made by Mr. Vale." **The names are canon now: Mike Cain, Suzan Cain.** The lines and the fire gag are proposals.
Place: inside *The Fifth Floor* (Vale's first job for him), or alone as a 20 s film. The picture itself holds the gag: a candle under his hair, a glass of water at her hand.

| # | s | Picture | Line |
|---|---|---|---|
| 1 | 4.0 | both at the table, in the campaign's frame; HE SAYS YES. | Vale: "Meet Mike Cain. And his lovely wife, Suzan." |
| 2 | 4.7 | Mike turns blue / turns red | Vale: "Mike listens to both sides." Mike: "Yes." / "Yes!" |
| 3 | 2.2 | Suzan, the smile | Suzan: "He says yes to everyone." |
| 4 | 3.4 | the hair smokes, then burns; he smiles on | Vale: "Mike Cain. On fire, for you." |
| 5 | 2.7 | both: she smiles at us; water crosses the picture; he drips and smiles; the music is dead | none |
| 6 | 3.5 | VOTE FOR CAIN. YES. a film by Mr. Vale | Vale: "Vote for Cain." Suzan: "Please." |

Rules: D104 (no party, country, flag, real slogan or person). Draft voices: Vale bm_george (picked), Mike am_michael, Suzan ef_dora (**both to be picked by Tomas's ear**).
Code: `wom_cain_ad_v1.py` (animatic on his picture). Missing for the film: her hand taking the glass and throwing (Runway, 1 take), lip sync, a vertical picture of the table.

**v2 (15:58):** `wom_cain_ad_v2.py`, 21.6 s: shots 4 and 5 are the two Runway takes (`runway_cain/README.md`). Still a draft: lip sync, voices of Mike and Suzan not picked, the paintings on the wall differ between shots 1-3 and the takes.

**v3 (Tomas, 16:11-16:13): the voices (Mike am_michael, Suzan ef_dora) and the text are approved; "music by Runway, fix the animation, titles as in Ruby's show".** `wom_cain_ad_v3.py`, 1080, 21.6 s.
- Music: `music/vote_for_cain_A.mp3` (Runway task d30c345f-075b-41e5-b9a2-1db98cdfec3a, 96 BPM); dead at the water, its own last bars under the end card.
- Titles: the strap of *Good Morning, Ruby!* (cream, a red edge, Inter).
- Animation: one set in all shots (r1's picture without fire); mouths warped from the drawing by the voice, 12 shapes a second; nods, tilts, blinks, the candle; a whip turn between his two sides; the card's words land one by one, confetti; Suzan comes up tired for "Please.".
- Checks: Whisper hears every line in the mix ("On fire for youth", "A plea is" for "Please."); the level is measured, nobody listened yet; no cold mute test.

**v4, decided in the grill (Tomas, 16:25-16:28):** more drawn frames, closer lip sync, a gag that touches: **"The hand"** (order 43): she reaches for his hand, he shakes the voters' on both sides; it replaces shots 2, 2b, 2c, the words stay. The swaying on the blue and red line is put aside.
Lip sync: v3's mouths follow loudness and never close; v4 takes them from the phonemes (E02's `e02_lips.py`) with drawn shapes, closed lips included.

**v4 board (16:36, Tomas's six drawings, `gemini_cain/43_a..f`; `wom_cain_board_v4.py`), about 27 s, no word changed:** 1 they hold hands ("Meet Mike Cain...") · 2 he lets go for the voters, her palm stays open ("both sides", "Yes." "Yes!") · 3 match cut on the same two handshakes: the rally · 4 our own front page HE SAID YES. / To everyone. · 5 Suzan close ("He says yes to everyone.") · 6 she blows him a kiss · 7 the heart flies over the candle, catches fire, lands in his hair (**proposal: her love lights the fire**) · 8-10 as in v3.
Runway proposed: R4 = 43_a -> 43_b (5 s), R5 = 43_b, the kiss (5 s); 200 each, his yes first. Rally and paper by code.
Open: the flags in the rally (D104 says no country); 43_f is not used as drawn (nonsense text, the name of a real paper).

**v6 (Tomas, 19:55-19:57):** `wom_cain_ad_v6.py`, 22.7 s. His wet hair springs up at 0:00 (the film's own last picture, backwards: the loop); the camera flies with the heart; the same Mike burns, from the tip the heart lit (r2, the burning man in front, stays as a reusable clip); captions a third bigger; the rally's bunting without stars and stripes.
**v7 (Tomas, /grill-me 20:06-20:08, all A; dead zones; the sheet "tinka" 20:12):** `wom_cain_ad_v7.py`, 23.3 s, 698 frames. The words, the voices and the music as before.
- The hand: the camera follows the hands (both of them, her empty palm, "Yes." and "Yes!" with the two handshakes, her eyes). The frame with HE SAYS YES. stays for the start, the rally and the water.
- His hair jumps only on the handshakes and in the rally. Her earrings hang on damped springs; at the end they swing hard, settle, and only then "Please."
- The fire lights him and the room, sparks, the guest behind leans away.
- Dead zones (top 192, description from 1440, buttons x > 940): faces, captions, HE SAYS YES. and the flame are clear. Left on purpose: her palm in the last hand picture (under the buttons), the handshakes during the fire (under the description), the newspaper's small print.
- Checks: -15.4 LUFS, -1.2 dB, jumps only at the cuts; Whisper hears every line but "for you" ("for youth") and "Please." alone ("A plea is"). Nobody has listened yet; no cold mute test.
**v8 (Tomas, 20:15: "the lips differ when Suzan speaks"; the sheet "tinka" 20:17):** the same `wom_cain_ad_v7.py`, now with `wom_cain_suzan_lips.py`: her own drawn lips parted along their line, in both her lines; the shared oval mouths are out. Lesson: a mouth from the shared set on a Gemini drawing changes the face the moment it speaks; part the drawing's own mouth.
