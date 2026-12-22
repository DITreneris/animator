# Season 2: the CEO office from inside — set page v1 (draft, not a lock)

Decided 20 Dec (Tomas, "A"): the bosses get a room of their own with its own TV, so a Ruby broadcast can be cut
between two audiences: the staff in the hall (split shot D) and the Client and Father in the office.

Sketch: `office_s2_v1.py` → `office_s2_v1.png` (+ `_checks.png`). Nothing here is locked; the lock comes after
Tomas approves the plan and the marks, the way `the-blueprint/set-16x9.md` names (the doc, then the marks, then a lock).

## Where it is

Don's office of the canon room (The Blueprint): the glass front with the blinds (`bp_set.OFFICE_GLASS`, 650–856) and
the CEO door (888). In season 2 it is the Client's office (he is CEO). Seen from the hall it stays exactly as the canon
draws it; this page is only the reverse: inside, looking at its back wall. The glass front is behind the camera.

## The room (world units as the Blueprint: 960 × 540, floor line F 400)

| Piece | Where | Note |
|---|---|---|
| Back wall | to F 400 | a step darker and warmer than the hall's sand (`WALL_O` 0.80/0.72/0.60) |
| Wainscot | y 300–400 | the CEO door's wood (`bs.WOOD`), panels in `WOOD_DARK` |
| Carpet | below F | deep wine: the boss's floor |
| **The TV** | picture x 372.7, y 58.3, w 214.6 (16:9) | **the same TV prop and the same rules as split D**: outer frame 73 % of the width, centred, top 13 %, bottom ~37 % |
| CEO chair | behind the desk, x 480 | the tall black chair of `bp_set.office_inside`, at character size, a gold stud |
| Desk | x 428–572, top 368, front plane 500 | executive desk, wood front, a blank gold nameplate (an icon, no words) |

## The marks

| # | Mark | Who by default | World (x, feet) |
|---|---|---|---|
| 1 | the CEO's chair, behind the desk | the Client | (480, 458) MID, scale 0.52 |
| 2 | the guest seat at the desk's left | Father, on his folding chair (Approved's), legs crossed (`rv_poses.father_folding` "B") | (398, 486), scale 0.5817 |
| 3 | standing at the desk's right | a visitor: Sofía, Don, Ruby | (592, 470) |

## Camera

One setup, split D's: zoom 1.75, centre (480, 254.2). Faces land in y 860–1340 at 1080 (the Client a little above
960, Father inside), clear of the captions band (y > 1440) and the right rail (x > 940, y 760–1720).

## Open (for Tomas)

- The season-2 looks (the Client as CEO, Sofía CEO, restored Don) are not drawn yet (season plan S0.5): the sketch uses
  the season-1 rigs.
- Whether the CEO door's sign changes from DON · CEO now the Client runs the company (a canon change: ask first).
- Mark 3's default visitor; a window or a portrait on the side walls (none drawn: the TV is the wall's one object).

## Sketch v2 (20 Dec, Tomas: "we already made the office with the window in The Double Agent, keep its style")

`office_s2_v2.py` is built on The Double Agent's inside-office frame S8 (`src/da_s8.py`, looking out through the
glass, 540x960 frame units): its wall (`da_set.IN_WALL`), the glass with jambs, sill and blinds (`da_s8.glass`), Don's
brown executive chair (`da_s8.chair` "D"), the desk with two drawers (`da_s8.desk`), the seated clip (`da_s8.seated`).
v1's wine carpet, wainscot and plain desk are dropped. The split's TV (D's rules) hangs from the ceiling in front of
the glass: **V1** blinds up (the hall behind the TV), **V2** blinds down. Review v1's gaps are kept (wall between the
TV and the chair; no figure touching another).

## v2 polish and the LOCK (20 Dec 2026, Tomas: "Lock")

Review v2 picked V1 (blinds up; V2's closed slats made a second rectangle around the TV and their lines fought the
silhouettes). Polished: the blind cords 30 % softer in this shot (`CORD_ALPHA` 0.70, The Double Agent's own drawing
unchanged); the three and the chair 10 frame units left (20 px at 1080) so Sofía clears the Shorts rail.

Sheet: `set_s2_cabinet_sheet_v1.png` (`set_sheets_s2.py`).

| | Value |
|---|---|
| Room | The Double Agent's S8 office (`da_s8`): wall, glass with jambs, sill and blinds up (tidy 8), chair D, the desk |
| TV | outer frame x 70–470, top 125 (frame units), on two rods from the ceiling in front of the glass |
| TV in the frame (1080×1920) | x 140–938 (74 %), y 253–709 (top 13.2 %, bottom 36.9 %) |
| Marks (frame x, feet, scale) | 1 the Client in the CEO chair (278, 748, 0.76; chair top 400) · 2 Father (102, 748, 0.84) · 3 a visitor (434, 760; Sofía 0.74) |
| Gaps | TV bottom to the chair's top ≥ 40 frame units; no figure touches another |


## Season rule: Ruby is in every episode (20 Dec, at the lock)

`ruby_season_gate.py` reads the episode table of `season-2-concept-v3.md` and `ruby-season-plan.json` and fails when
an episode has no Ruby (in person, on her show, or on a TV in the hall or the cabinet). The plan file holds only
Tomas's picks (with the decision they come from); the gate never fills an episode in by itself.
