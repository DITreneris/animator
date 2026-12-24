# Season 2: what canon we reuse, and what is missing (assets v1, 16 Dec 2026)

> **22 Dec:** the cast's season 2 looks and libraries (Sofía's hands and faces, Don's faces 120-123, the CEO, seated, club manager and ring looks) are listed in plan v4 §1 and uptimez `docs/sofia-library-v3.md`; the wardrobe is D80.

For people and agents about to draw anything for season 2. Read against [`season-2-concept-v2.md`](season-2-concept-v2.md). Checked against the freshest canon: `DITreneris/uptimez` `main` at `741467b` (PR #55 merged: the big hands and the cast pose libraries) and `animator` `main` after #253 (*Coming to the Meeting*: the building is drawn) and #254 (the concept).

**Rule (CANON.md, process v2 rule 9):** nothing marked **missing** below is drawn straight into a shot. A new place gets a set page, a new prop gets a prop sheet (the thing, its black silhouette, at full size and 270 px), a new person gets a character sheet, a new hand job gets a row in `uptimez/docs/rules-hands-and-phones.md`, each approved by Tomas first.

**In short:** Act I (01–09) is built almost entirely from what exists. New drawing starts with the club (episode 10). The hidden cost of the season is the backgrounds of the repeated sale and the TV frame, not the club.

## 1. Places

| Place | Episodes | State | Source |
|---|---|---|---|
| The office, the canon room (*The Blueprint*) | all | **exists** | `src/bp_set.py`, 9:16 through `pt_room`; `the-blueprint/set-16x9.md` (uptimez) |
| The office after the blast (soot, the throne) | 01 | **blocked on episode 17**: its last frame is not drawn | branch `uptimez-arc-v3` |
| Facade, lobby, lift, landing | 01, 10, 17 | **exists** (drawn for *Coming to the Meeting*) | `src/bld_set.py`, `src/bld_rooms.py`, `series/building-set.md` |
| DOWNTIME, outside | 04, 08 | **exists** | `bld_set.cafe`, `bld_set.cafe_corner`, `series/building-gemini-cafe-downtime-v1.png` |
| DOWNTIME, inside | 04, 08 | **missing.** Furniture can come from the *I Will Replace You* cafeteria kit | `src/cafe_kit.py` (counter, table, chairs) |
| The TV studio (DOWNTIME redressed) | 04, 09 | **missing**: a redress table on top of the missing interior | — |
| The roof terrace | only if a script asks | bird's eye only + a Gemini frame | `bld_set.roof`, `series/building-gemini-roof-v1.png` |
| Backgrounds of the repeated sale (the neighbours) | 02, 05, 13 | **missing**: one per client. Only bird's-eye facades exist | `bld_set.brick_shop`, `series/building-gemini-bagels-v1.png` |
| The Client's garage | only if a script asks | **exists** | `src/of_set.py`, `the-offer/the-offer-set-v2.md` |
| The club: door, room, gambling table | 10–16 | **missing.** *Office Noir 5*'s club is a dream facade on a square, black and white: a reference only | `src/square_on5.py` (`club`) |
| The cell / booking | 17–18 | **missing** | — |
| Inside the car (Pam drives) | 18 | **missing** | — |

## 2. Props

| Prop | State | Source |
|---|---|---|
| **The TV in the office** | **exists**: the canon room's wall screen UPTIMEZ FIND | `the-blueprint/set-16x9.md`: Screen UPTIMEZ FIND (148, 48, 136×72) |
| **The counter** | **place exists**: that Find screen, or the robot's face screen (series look). The counter state itself is new | — |
| **The MENTIONED stamp** | **template exists**: the ONBOARDING COMPLETE stamp; only the word changes | `src/ob_storyboard.py`, `src/bp_scenes.py` |
| **The portrait with the black ribbon** (01's opening) | **exists**, an opt-in layer marked "after E17" | `bld_rooms.portrait(ribbon=True)`, `LAYERS` "ribbon" |
| The throne, its swing ticket | **exists** | `dh_props.ceo_chair`; ticket per CANON.md Props |
| Mugs, Pam's mustard mug | **exists** | `da_cups` |
| Phones | **exists** | `phone_grip` v4c, `phone_gate` |
| Sheets, invoices | **exists** | `kit.file_sheet`; the $80 invoice look (*Daddy's Home*) |
| Handcuffs (the arrest) | **row exists**, but the cuffs are *Mandatory Fun*'s yellow toy. Real ones need a colour and a sheet | `canon_hands.cuffed_wrist` |
| A car from the side | **exists** (street side view) | `bld_rooms.car_side`, `bld_set.car` |
| A limousine | exists, but it is Mom's dream limo with the curler mascot | `src/car_on3.py` (`limo_front`, `limo_side`) |
| **Father's car (the prize)** | **missing: sheet.** Episodes 12, 15, 16, 18 hang on it | — |
| **The contract** | **missing: sheet** | — |
| **The car key** | **missing: sheet** | — |
| Velvet rope, gambling table, chips, cards, the club's sign | **missing** | — |
| Bars, the cell's bench | **missing** | — |
| Studio dressing: logo, lights, chairs | **missing** | — |

## 3. People

| Who | State |
|---|---|
| Don, Sofía, Pam, the Client, the robot | sheets exist; **Gemini pose libraries exist** (`uptimez/docs/cast-pose-library-v1.md`, `pic_hands/<who>_gemini/library_v1/`) |
| Father | Gemini library and rigs (`dh_*`) exist; **no sheet in `characters/`**, in either repo |
| The bodyguards ("the bad people") | rigs and `guard_clasp` hands exist; **no sheet in `characters/`** |
| Mom | sheets exist; **no Gemini pose library** (the only lead without one) |
| **The host** | **missing**: sheet, voice, hands |
| **The officer** | **missing** |
| **The neighbours (clients of the sale)** | **missing**: 3–6 one-offs |
| Season 2 looks | **missing**: restored Don, the Client as CEO, Sofía, Sofía as CEO in the finale |

## 4. Hand jobs (`uptimez/docs/rules-hands-and-phones.md`)

| Job | Row |
|---|---|
| Signing with a pen | `pinch` v9.1 **exists** |
| Holding the contract | `clutch`, `board_two`, `sheet_hold` **exist** |
| Keys handed over / on a table | `palm` over keys **exists** (*Office Noir 5*, gloved) |
| Handcuffs | `cuffed_wrist` **exists** |
| Hanging a frame | **exists** |
| **A handshake** (the sale template) | **missing.** The page only warns that two hands near each other read as one; there is no job row |
| **Stamping** | **check**: whether *The Onboarding*'s robot stamp can become a row |
| **Dealing cards, pushing chips** | **missing** |
| **Driving** | **missing** |

## 5. Order of drawing

**Before Act I (Season 0):**
1. Sheets for the contract, the car key, the MENTIONED stamp and the counter (the stamp and the screen exist; only their content is new).
2. The sale template: the handshake row, the first neighbour's background.
3. DOWNTIME inside, the studio redress, the host's sheet.
4. The gaps that exist already: Father's and the bodyguards' sheets, Mom's pose library.

**Before Act II:** the club (door, room, table), the velvet rope, Father's car sheet.
**Before Act III:** the cell, the officer, real handcuffs, inside the car.

## 6. Risks

1. **The TV in 9:16.** The canon room's Find screen is small (136×72 in the 16:9 frame). Characters must stay big (Tomas's rule), so the host on the TV needs a close insert or a cut, not the room's wide. Open decision O7.
2. **The sale backgrounds.** "Only the background and the client change" means one new place and one new person per sale: six sales are six backgrounds and six clients. Cheapest: Gemini backgrounds of the building's neighbours, the way the building frames were made.
