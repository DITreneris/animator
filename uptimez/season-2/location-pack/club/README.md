# The club kit: Dad's closed club, full of people (reusable, season 2)

Tomas, 31 Dec: "visas turinys bus reusable klubo scenom". His Gemini pictures and clips, plus a small module. First film: *We're Closed* (the money heist 1). Sheet of everything: `club_kit_sheet.png` (`python3 demo.py`).

| Folder | What |
|---|---|
| `sets/` | five empty sets, 1449x2576: `front` (the door's view), `window` (from below, wooden ceiling), `above` (the round table from the rope), `side` (bar left, bare wall and brass rail right), `sign_wall` (close, the rail across) |
| `sign/` | the flip board on its axle, OPEN 000 to CLOSED 180 by 30 degrees, clear ground, 1024x512 |
| `neon/`, `clips/neon.webm` | HOUSE Always WINS on the `window` set: off, HOUSE, HOUSE Always, all; the clip is 6 s, 24 fps, flickers, words light one by one at 3.1-3.7 s |
| `props/` | 37 pieces on clear ground, 512x512: cards, chips and stacks, cash, cigar, holder, ashtray, bottles, whisky, lamp, revolver, ten shards |
| `dad/`, `clips/dad_shot.webm` | Dad with the revolver on green: front, from below, from above (eyes on the table); the shot from the side, 32 frames, 16 fps, muzzle flash on frame 10, he only blinks |
| `clips/filipe_walks_in.webm` | the thief opens a door and walks in, 48 frames, 24 fps, clear ground, the door frame is in the clip |
| `guests/` | five guests cut out, 1080x1920, four pictures each: 1 calm, 2 flinch, 3 scream, 4 hands up and staring. `bar` = moustache and the lady in red (belongs on `sign_wall`, their waists end at the bottle tops), `poker` = blonde, the big man, white jacket (on `side`, put `table` over them). Timing in Tomas's preview: calm, flinch 0.1 s, scream 0.2 s, stare |
| `clips/dad_shoots_table.webm` | the whole room from the rope, 63 frames, 24 fps, with sound: Dad raises the revolver (8), winks (11), fires at us (15), eight players panic, one never moves |
| `club_kit.py` | `room`, `table`, `table_above`, `people`, `seated`, `sign`, `neon`, `prop`, `card`; the guests are shadows from Office Noir 3, burgundy with a lamp rim |

## What to watch
- Order: room, people, Dad, then `table` over them (same `dark`).
- `dark=.30-.45` keeps Dad the brightest thing; the sets are bright as painted.
- `front` and `side` have a black DIAMOND painted on one card: lay `card(..., "b")` over it, (912,1560) and (914,1480), turn .42, size 1.42.
- The other neon take is spelled "Allways": do not use it.
- Raised hands right behind Dad's head read as rabbit ears: guests stand at the frame's edges.
- Nobody sits in the line of the barrel, or the shot reads as a killing.
- The guests have no faces and no names. The club is warm until E12.
- The mp4 takes are not in git: Tomas has them.
