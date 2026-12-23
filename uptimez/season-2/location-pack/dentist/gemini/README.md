# Dr. Otto's practice: Gemini repaints (order 27), 22 Dec

| File | Verdict | Measured |
|---|---|---|
| 27a_lobby_door_glass_cold.jpg | OK, plate candidate | 100 % of the work frame's edges matched; no doubled line in the overlay |
| 27a_lobby_door_glass_lit.jpg | OK, plate candidate (the door's glass lit: "Otto is in") | 100 %; differs from the cold take on 13 % of pixels (the whole grade, not only the glass) |
| 27c_surgery_patient.jpg | OK | 97 %; HEAD and SHOES slots kept; TV blank and in place; spittoon, sink, tray as ordered |
| 27d_surgery_empty_REJECTED.jpg | fail (replaced by 27d2) | 98 % against its work frame, but against 27c: the head rest moved (two pads in the overlay), a tray table added on the seat, a DENTIST door painted on the west wall (no door there: the surgery's door is in the east wall; and a second word inside). Same file sent twice (identical bytes) |
| lobby_reverse_door_REJECTED.jpg | fail (not ordered) | Otto's door on the slats wall (east); in the set it is in the west wall beside the lift, i.e. on the right of this view and near the camera |
| 27d2_surgery_empty_raw.jpg (take 2 of the edit) | OK as a source | changed outside the chair zone of 27c: 0.01 % (take 1: 0.42 %, the stool and lamp redrawn) |
| 27d2_take1_REJECTED.jpg | fail as a plate | the spittoon and sink gone; used only for the cabinet behind the old sheet |
| **27d2_surgery_empty.jpg** | **the empty plate** | 27c everywhere except the chair (take 2) and the cabinet behind the old sheet (take 1, since take 2 drew drawer lines there); 7.2 % of pixels differ from 27c, all inside the chair zone. Built by `build_27d2.py` |
