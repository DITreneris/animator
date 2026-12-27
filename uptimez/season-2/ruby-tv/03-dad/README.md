# Ruby TV 3: *LOST COUNT*
**v2, 27 Dec 2026** (v1 approved by Tomas 26 Dec, reopened for her hand). Cover C, *WHOSE MONEY?* (`covers/cover_dad_C_v2.png`). 19.5 s, 585 pictures, 1080x1920, 30 fps, a seamless loop: the last half second is the opening before its first word.

Ruby interviews Dad at his table in the Golden Lion. She asks where his money comes from; he only counts.

    sh build.sh <uptimez repo> [work dir]        # -> Ruby_TV_3_LOST_COUNT.mp4 (not committed)
    SHOTS="13 14" sh build.sh ...                # one file a shot: renders only those again, then joins

| s | Shot | Line |
|---|---|---|
| 0.0 | Dad holds the hundredth note over the tower; her microphone touches it, it leans, it falls; his hand stays up, then comes down | DAD Ninety-nine. |
| 2.1 | the two of them, money everywhere | RUBY Where does your money come from? |
| 3.6 | a dead pause; he sweeps the money away, lays one note | DAD One. |
| 5.5 | Ruby alone | RUBY One what? |
| 6.4 | another note, then he looks up at her | DAD Two. |
| 7.3 | she holds the microphone out | RUBY You talk. |
| 8.4 | Dad has it: he looks at it, then at her | |
| 8.9 | her hand is free, she builds the tower | RUBY I'll count. One, two, skip a few, ninety-nine. |
| 11.7 | Dad asks | DAD And your money? |
| 13.1 | close-up: us, Dad, us, the tower; she smiles | |
| 14.4 | one finger up, then she pushes the tower | RUBY Whoops. |
| 16.7 | the same finger pushes the heap off the table; she lays one note | RUBY One. |
| 18.0 | he lays another; one eyebrow goes up | DAD Two. |
| 19.0 | the opening again, up to its first word | |

- **Kept on purpose:** she pushes the tower deliberately, not by accident; Dad's eyebrow is saved for the last "Two."; Dad stays calm and is never funny on purpose. On air nobody learns that he pays for her show.
- **Hands are Tomas's Gemini pictures** (`gemini/*_take*.jpg`), never drawn in code. A work frame must already have the hand in place; one order at a time. The other work frames and hand examples are not in git.
- **Money:** `money_tower.py`. The notes that fall are the notes of the tower, so the money never vanishes. `LOOSE` (notes sticking out) and `SHADE` (shadow on the table) are opt-in.
- **Her microphone is in one hand all the way**, the left, the one she holds out. At her mouth it is the hand of Tomas's take ([`ruby-talk`](../../runway/reusable/ruby-talk/)) mirrored onto the rig: `talk_()` in `work/film.py`, `turn` swings it away from her mouth.
- **`RIG.body` alone is her picture with the arm cut off.** An empty arm is `arm_down()`.
- **Dad's note waits above the tower.** His hand is drawn behind the money, so going down it went behind it.
- **Three half seconds were put in** (`TAKE`, `SWP`, `BACK`). The shot list and the voices keep their first times: `frame()` and `LT()` move them. Shots are now 0-20.
- **The loop:** the caption comes two pictures before the end, so nothing changes at the join; the music at the end is the bar before the theme's downbeat at 12 s, so there is no silence. `uz_check.check_film` passes.
- **Files run in a chain:** `work/film.py` reads `polish`, `animatic`, `singles`, `board`, `p`, `m`, `r`, then `sheet_money.py`.
- **Voices:** Ruby Kokoro `af_sarah`; Dad `dh_voices` (am_onyx + bm_george, 3 semitones down). `work/voices.py`, then `work/times.py` for the lips; both need `KOKORO_DIR`. "Oops." was heard as "Loops" in the mix, so it is "Whoops.".
- **Dead zones:** captions end above y 1440 and clear the buttons. Left under the button column: Dad's ear and shoulder, the edges of the money, about 20 px of Ruby's tower.
- **Known limit:** beside the tower her hair is cut a little on the left; further in, her finger goes through the money.
- **"We'll be right back."** was cut here and is kept for another Ruby TV film.
