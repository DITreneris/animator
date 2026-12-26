# Ruby TV 3: *LOST COUNT*
**Film approved** by Tomas, 26 Dec 2026. Cover C, *WHOSE MONEY?* (`covers/cover_dad_C_v2.png`). 18.0 s, 1080x1920, 30 fps, a loop: "Two." cuts hard to "Ninety-nine.".

Ruby interviews Dad at his table in the Golden Lion. She asks where his money comes from; he only counts.

    sh build.sh <uptimez repo> [work dir]        # -> Ruby_TV_3_LOST_COUNT.mp4 (not committed)
    SHOTS="13 14" sh build.sh ...                # one file a shot: renders only those again, then joins

| s | Shot | Line |
|---|---|---|
| 0.0 | Dad counts; her microphone touches the tower, it leans, it falls | DAD Ninety-nine. |
| 2.1 | the two of them, money everywhere | RUBY Where does your money come from? |
| 3.6 | a dead pause; he sweeps the money away, lays one note | DAD One. |
| 5.5 | Ruby alone | RUBY One what? |
| 6.4 | another note, then he looks up at her | DAD Two. |
| 7.3 | she takes over and builds the tower | RUBY You talk. I'll count. One, two, skip a few, ninety-nine. |
| 11.2 | Dad has the microphone | DAD And your money? |
| 12.6 | close-up: us, Dad, us, the tower; she smiles | |
| 13.9 | one finger up, then she pushes the tower | RUBY Whoops. |
| 16.2 | she lays one note | RUBY One. |
| 17.0 | he lays another; one eyebrow goes up | DAD Two. |

- **Kept on purpose:** she pushes the tower deliberately, not by accident; the loop is a hard cut; Dad's eyebrow is saved for the last "Two."; Dad stays calm and is never funny on purpose. On air nobody learns that he pays for her show.
- **Hands are Tomas's Gemini pictures** (`gemini/*_take*.jpg`), never drawn in code. A work frame must already have the hand in place; one order at a time. The other work frames and hand examples are not in git.
- **Money:** `money_tower.py`. The notes that fall are the notes of the tower, so the money never vanishes. `LOOSE` (notes sticking out) and `SHADE` (shadow on the table) are opt-in.
- **Files run in a chain:** `work/film.py` reads `polish`, `animatic`, `singles`, `board`, `p`, `m`, `r`, then `sheet_money.py`.
- **Voices:** Ruby Kokoro `af_sarah`; Dad `dh_voices` (am_onyx + bm_george, 3 semitones down). `work/voices.py`, then `work/times.py` for the lips; both need `KOKORO_DIR`. "Oops." was heard as "Loops" in the mix, so it is "Whoops.".
- **Dead zones:** captions end above y 1440 and clear the buttons. Left under the button column: Dad's ear and shoulder, the edges of the money, about 20 px of Ruby's tower.
- **Known limit:** beside the tower her hair is cut a little on the left; further in, her finger goes through the money.
- **"We'll be right back."** was cut here and is kept for another Ruby TV film.
