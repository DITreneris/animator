# Word of Mouth: *The Fifth Floor* (with *At Three* folded in) · film plan v1 (26 Dec 2026)

Paper only. **His** = Tomas said it. All else, every other line included, is a **proposal**. Replaces the outline in `5-the-wrong-floor-v2.md`. Paths are from `uptimez/season-2/`; **WM/** = `episodes/inserts/word-of-mouth/`, **POL/** = `characters/politician/`.

## 1. One line
**Vale waits all day for one clean family portrait; the dust spoils every new one, and the old one shows somebody nobody mentions.**

**Why now.** *The Official Photo* leaves Cain ruined on air, so he needs a happy family. It is Vale's first house call to the flat.
**Hands on to the finale:** a strip of photograph in Suzan's fist, and a question nobody in the film asks twice.
**Slot:** E14 → E15 (proposal). He fixed the order, after *The Official Photo* and before *The Wrong Floor*; I found no episode number.

**Wants.** Vale wants one clean picture. Cain wants to look like a father. Suzan wants somebody to ask. **Status:** Vale falls from director to witness; Suzan, silent all film, ends up holding the only thing that matters.

## 2. Protect list
1. The ribbon cut across the crack: he opens the damage instead of repairing it.
2. The watch: three, then **five**. It is not Otto.
3. One **teal** lock at the edge, matched against every head in the room. It fits none.
4. "Nobody." (pause) "Nobody asks."
5. She keeps the strip. We never see its front.

## 3. The strand: checked against her sheet
I opened `characters/npc_walkers/waitress/sheet_32a_picked.jpg`. Zoe's hair is **teal, not light blue**: the median of the lit hair there is about RGB 100, 183, 176. Short, ragged, pointed tips, a dark grey-teal root at the crown, a dark brown outline. **Draw the lock from this sheet, tip and all.** A light blue strand would not be hers.

**Three things in the same room are nearly the same colour:**

| Thing | Seen in | Fix |
|---|---|---|
| the boy's headphones (about RGB 80, 177, 188) | `POL/gemini/family_front_picked.jpg` | the lock is at the picture's **left** edge, beside Suzan; the boy is in the middle, a head away |
| Mr. Vale's scarf | `location-pack/vale/gemini/people/31b_vale_moves_A.jpg` | he stands on the right; his scarf is out of the close-up |
| the paper in the empty frame (pale grey-green) | `location-pack/politician-flat/flat_work_v1.png` | the photo's own ground is warm cream |

The lock must read as **hair**: three pointed tips, one flick outwards. No ear, no ring, no eyebrow: those would give the answer.
**What a viewer gets:** somebody was cut out, and Suzan minds. Who remembers the waitress of E04 may guess. Nobody says waitress, daughter or a name.

## 4. Shots, 28.4 s

| # | s | Size | Picture and action | Line | Who sees what | Asset |
|---|---|---|---|---|---|---|
| 1 | 2.4 | M | The flat. A red ribbon hangs across the crack. Cain with giant scissors, held 0.4 s. **At 0.8 s: snip.** The crack runs on down the wall. A lump drops into his hair and is gone. He smiles | none | Cain sees only us | flat: **42a, missing**; Cain with scissors **NEW** (N1); ribbon, crack, lump: code (`bits()` in `WM/wom_00_cut_v5.py`) |
| 2 | 1.8 | M | Vale lines them up under the frame: Suzan left, boy in the middle, Cain right. All three smile. FLASH | VALE "Happy family. Smile." | they see Vale's camera | `POL/gemini/family_front_picked.jpg`, waist up; Vale `location-pack/vale/vale_people_v1.py` |
| 3 | 1.6 | insert | The print slides out: three smiles, all white with dust | none | we see it with Vale | code on the family picture; dust from `WM/wom_01_board_v4.py` |
| 4 | 3.4 | split | Vale on the phone above, Otto below, drill in hand, proud | VALE "When do you drill?" / OTTO "At three. Always at three." | each hears, neither sees the damage | `vale_phone`; Otto with the drill: shot 6a of `WM/wom_01_cut_v2.py`, without the mouth round it |
| 5 | 1.8 | insert, M | A watch, very big: **3**. The lamp shakes, dust falls. All brush a shoulder in one movement, Vale's own gesture | none | all look at the floor: Otto | watch face: code, no wrist; `vale_dust`; shoulder dust: code |
| 6 | 1.8 | M | Smiles again. FLASH. A clean print starts to slide out | VALE "Now. Smile." | they think it is over | as 2 |
| 7 | 2.6 | insert, split | The watch: **5**. Dust again, thicker, over the print. Otto below shows two empty hands | OTTO "Not me!" | Vale sees Otto's hands | watch: code; Otto pose 14, `characters/new_faces_library/bodies_v2/otto_09-16_A.jpg` |
| 8 | 1.2 | M | Nobody speaks. All look **up**. Suzan was already looking up | none | the ceiling | Cain head 2 and Suzan's tired face from their sheets, pupils up in code |
| 9 | 1.8 | M → CU | The shake knocks the gold frame crooked. From behind **his own portrait** (hung there since *Crisis Management*, 27 Dec) the **old** family photo slips, and its folded left edge springs open | none | only Vale turns | frame: code on 42a |
| 10 | 2.6 | CU, 3 quick matches | The edge fills the screen: **one teal lock**. Vale's eyes go from it to the hair in the room: silver. Brown. Brown | VALE "Who is that?" | Vale alone counts | photo: code from the family picture; lock from Zoe's sheet; heads from the sheets |
| 11 | 4.0 | 2-shot | Cain answers at once, to the camera. Suzan does not smile | CAIN "Yes!" / SUZAN "Nobody." (pause 0.8 s) **"Nobody asks."** | Cain looks at the lens, Suzan at the lock | `WM/voices_cain/yes2.wav`; Suzan's heads, `POL/gemini/suzan_sheet_picked.jpg` |
| 12 | 1.8 | insert | The giant blades close on the fold. The strip falls, its **back** to us. Her fingers shut on it | none | only we see that she keeps it | blades: code, no hand; the closing hand **NEW** (N2) |
| 13 | 1.6 | M | The picture hangs straight: three people, perfect. Cain takes the scissors back and turns to the crack. A new ribbon | CAIN "Perfect!" | he sees a wall to open | as 1 |

**First joke, physical:** the snip at 0.8 s and the lump that vanishes in his hair by 1.0 s.
**First frame:** Cain, open scissors, whole ribbon, crack short. **Last frame:** the same pose, a **new** ribbon lower down, on the longer crack. The seam is a match cut on the scissors with the wall cleaned: he opens it for ever. Not a rewind.
**Rhythm unlike the other films:** one room, one pose, three flashes. No machine, no CUT button; that is kept for the finale.

## 5. Lines and voices

| Speaker | Voice | Lines | Status |
|---|---|---|---|
| Vale | `bm_george` (his) | "Happy family. Smile." · "When do you drill?" · "Now. Smile." · "Who is that?" | proposals |
| Otto | `am_puck` (his) | "At three. Always at three." · "Not me!" | from the old outline; proposals |
| Cain | `am_michael` (his) | "Yes!" (take exists) · "Perfect!" | proposals |
| Suzan | `ef_dora` (his) | "Nobody." … "Nobody asks." | proposal |

**Suzan's line, pick:** **A (recommended)** "Nobody." … "Nobody asks." Two short lines with a pause, his rule of 24 Dec, and the second turns the first round. **B** "Nobody." … "He never looked." Explains more. **C** "An old picture." … "Very old." Hides more.
All in bubbles: a room, not a broadcast.

**Sound:** drill and crumbling under the picture. Each has its picture too (lamp shakes, dust, watch). Room tone runs through the seam.

## 6. Dead zones
Vale's table line is y 1440, so everybody stands behind it from the waist up. The gold frame in the work picture is x 360-720, y 302-730: safe. The lock goes at the left, x 150-450, y 500-1000, far from the buttons. Watch digits centred, y 600-1100. Cain at the right: his face left of x 940 in shots 2 and 6.

## 7. Reuse
Flat layout; family picture; Cain's and Suzan's sheets; Vale's phone and dust poses; Otto pose 14 and his drill picture; dust, lump and crack code; "Yes!".
**Gives back:** the watch insert; a photo print that slides out (*The Official Photo* can use it); ribbon and scissors; the cut portrait and its strip, **which the finale needs**.

## 8. Missing

| # | What | Who | Cost |
|---|---|---|---|
| 42a | the flat as a finished picture. The order is written (`gemini-orders/42_politician_flat_family.txt`); I found only the work frame `location-pack/politician-flat/flat_work_v1.png` | Gemini, Tomas; 1 attachment | free |
| N1 | Cain, waist up, giant scissors in both hands, the public smile | Gemini; attach `POL/SOT_politician_v2.png` and a work frame | free |
| N2 | Suzan's hand closing on a strip of paper, green sleeve | Gemini; 1 work frame + her sheet | free |
| code | watch, print, ribbon, crack that grows, frame that tilts, photo with a fold, lock | code | free |
| voice | five new Vale and Otto takes, two Suzan, one Cain | Kokoro | free |

No Runway: **0 credits**. If shot 12 looks stiff, one 4 s take of the hand is 128.

## 9. Clashes
- **S15 (ledger):** first state "a hand at the edge", second "the cut with one teal lock". This film is the second. I did not find the first in any film; the lock then carries the clue alone. `family_front_picked.jpg` shows three people only, so nothing leaks from it.
- **The photo cannot be very old:** her hair is already teal. A childhood picture would need another hair colour and would kill the clue. Say "the last one", never "when she was little".
- **S16** (the bomb; S14 until 26 Dec): plaster, crack and a "5" are allowed. Nobody says why it falls at five. The dial shows 5 as an hour; the finale makes it a floor.
- **E05:** Otto blames the explosion for the ceiling (his, 24 Dec), and "Dr. Otto" shows his own drill doing it. Both stay true: the drill at three, the damaged floor above at five. E05 also shows Don's stamp upstairs shaking Otto's ceiling: at five the dust may **jump** once, as from a blow above. A viewer of E05 smiles; the rest is kept for the finale.
- **Suzan leaves Mike after the elections** (his, 24 Dec, from the project memory; no election date in the season files). So this film must stand **before** the vote; the cut strip is what she will carry out.
- ***A Star for You*** ends on a cut-out woman. Here scissors, not the red button, and Vale does not do it.
- Colour: Suzan's green dress beside a teal lock. Leave one cream finger's width between them.

## 10. Tests and weak spots
1. **"Whose hair is it?"** Stills 9, 10, 11 to three cold viewers. Right answer: "somebody missing from the family". Fail if two say headphones, scarf or a stain; fail the other way if two say "the waitress".
2. **Two stories in one film** (who drops the dust, who is on the photo). Shot 9 must be caused by the dust at five, or they fall apart. If long, trim shot 6 first.
3. The strip's back must be blank. If its front shows for one frame, the finale is gone.

## 11. Picks for Tomas
1. **Suzan's line:** A / B / C above. **A.**
2. **The strip:** **A** Suzan cuts it and keeps it · B Cain cuts it himself and it falls into the bin. **A:** then the finale has a prop that fits.
3. **Slot:** **A** E14 → E15 · B soon after E10. **A:** the second picture of the same man should not follow the first at once. It depends on when the vote is; that is his to say.

**Effort M.** Blocked by 42a and N1.
