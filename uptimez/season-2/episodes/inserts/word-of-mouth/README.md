# Word of Mouth (insert before E05): board v1

`wom_board_v1.py` builds seven stills on the existing plates (the 27c/27d2 surgery with the season TV, the 27b front
room with its props, Ruby's library frames) and a sheet at 270 px; output in `board/` (not committed).
Rough: people are cut-outs from the Gemini pose sheets, stood at the set's own scale by the plate's camera (`stand`);
no hands rows yet; heads go in the patient slot measured on the 27c plate (HEAD 316,1486; SHOES 1321,1705 at 1512).
The sparkle is `../../../fx/sparkle.py` (reusable: `draw(img, x, y, size, t)`, a life t 0..1: pop, hold, fade).

Known faults of v1 (for the next pass): the Client's S1 sheet still wears the name badge (D81; cast order 23 pending);
Ruby on the phone (R17) has a closed mouth, so her sparkle has no smile under it (needs a smiling phone face); the
Client's phone in the chair and Otto's drill are not drawn (Gemini hands rows); beat 6 (the last sweet) has no hand
on the jar.
