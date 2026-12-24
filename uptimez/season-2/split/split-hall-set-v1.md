# Season 2: the hall split shot (D) — set page v1, LOCKED 20 Dec 2026 (Tomas: "Lock")

Decided 20 Dec (grill: one room, the canon room, four fixed marks, the broadcast as a picture on the screen, three
bridges: remote, glass, live link) and polished by two reviews (A–E → D: the TV a physical object of the office).

Sheet: `set_s2_hall_sheet_v1.png` (`set_sheets_s2.py`). Code: `split_s2_v1.py`, layout `"D"`.

| | Value |
|---|---|
| Room | the canon room (The Blueprint, `bp_set` / `pt_room`), unchanged: no wall item covered, route A not needed |
| Camera | centre (165, 254.2) world, zoom 1.75 (540×960 frame at 2×) |
| TV | the season-2 office TV (black bezel, stand-off shadow, glass sheen, power light); picture x 57.7, y 58.3, w 214.6 (16:9), on the free wall over the glass door, its bottom above the door's head (186) |
| TV in the frame (1080×1920) | outer frame x 146–936 (73 %), y 258–717 (top 13.4 %, bottom 37.3 %), centred |
| Marks (world x, feet, scale) | 1 Don (158, 500, 0.60) · 2 Pam (128, BACK 418, 0.62) · 3 Sofía (70, MID 458, 0.47) · 4 the robot (236, MID 458, 0.48) |
| Laptop (added 22 Dec, Tomas) | the office laptop on Pam's desk at mark 2, lid toward the camera, screen MENTIONS n; the counter of E04–E09 (secret S2). Pam taps it; Father taps it and slides it back in E07 |
| Rule | any rig may stand on any mark at its home scale; faces in y 960–1440, clear of the rail (x > 940) |

The CEO office is its own room with its own TV (`ceo-office-set-v1.md`), so the hall has one TV and the desk-side
layout (E, a TV over the office glass) is dropped.

Open before the lock: the season-2 looks (S0.5); the watchers' eyes on the screen (reaction library).


## Season rule: Ruby is in every episode (20 Dec, at the lock)

`ruby_season_gate.py` reads the episode table of `season-2-concept-v3.md` and `ruby-season-plan.json` and fails when
an episode has no Ruby (in person, on her show, or on a TV in the hall or the cabinet). The plan file holds only
Tomas's picks (with the decision they come from); the gate never fills an episode in by itself.
