# Season 2: Ruby's studio at DOWNTIME (S-STUDIO), set page v1 (draft, the lock on Tomas's word)

This set closes asset plan 01–09 build step 1. Before this page, S-STUDIO was listed as "MISSING as DOWNTIME". It is
locked the same way as the hall (`split-hall-set-v1.md`) and the office (`ceo-office-set-v1.md`): first this page, then
the marks and the check, then Tomas's "Lock".

| Item | Source |
|---|---|
| Sheet | `set_s2_studio_sheet_v1.png` (made by `studio_set_sheet_v1.py`, which exits 1 on any miss) |
| Code | studio v3 "C" (`studio_downtime_s2.py`, `V3`, approved, unchanged), drawn with `studio_sun_panel_v1.studio_with_sun` |
| Cameras | the map in `s2_cams.py` |

**Where it is (Tomas, 22 Dec):** a storeroom **behind** the DOWNTIME café. The set is a painted city board and furniture on
a red carpet; behind the board are bare concrete, pipes, coffee sacks, crates and stacked chairs (E02 key 29-5). The café
is a separate place and is not seen here. The broadcast crop does not change. ST-BTS (the café behind the set) is
superseded for E02.

## The room (frame units 540 × 960; a flat set, so cameras are crops)

| Piece | Where | Note |
|---|---|---|
| Title band GOOD MORNING, RUBY! | y 0–96 | always drawn, so it counts as a sign |
| BREAKING NEWS screen | (11, 129, 204, 125) | a sign: whole in the frame or out of it |
| Clock 06:59 + LIVE | (351, 139, 172, 97) | a sign |
| Window, city, sunrise | y ~100–380 | background |
| **Gold sun panel** | centre (418, 512), r 64 | the guest's halo. A wall panel in the wide, a halo in the broadcast. In ST-BTS it is foil on cardboard |
| Armchairs (v3) | x 122 (turned right) and 418 (turned left); seat y 677 | cream club chairs, scaled 1.2 |
| Table + two mugs | (270, 715) | the props stay above the caption zone |
| Rug | centre (270, 715) | |
| Plant (left) / lamp (right) | x 30 / 512 | the wide shot only |
| Caption zone | y > 720 | the floor. Story props never go there |

## The marks (head centres of a seated figure)

| # | Mark | Who by default | Head (x, y) |
|---|---|---|---|
| 1 | the host chair | Ruby | (122, 512) |
| 2 | the guest chair | the guest (Don in E02) | (418, 512), on the sun's centre (measured offset 0.0) |

## Cameras (cx, cy, z)

| Setup | Value | Job |
|---|---|---|
| ST-W | (270, 480, 1.00) | the wide: the whole set and the signs |
| ST-C | (270, 617, 1.40) | the broadcast crop. Signs are out of frame and both chairs are cut equally. The guest's face sits above the rail: at z 1.36 it fell into the rail, and the check caught it |
| ST-1 | (418, 560, 2.00) | the guest single, under the halo |
| ST-2 | (122, 560, 2.00) | the Ruby single (the frame clamps at x 0). It has no halo: the sun belongs to the guest |
| ST-BTS | `s2_bts_v2.py` | the paper studio inside the DOWNTIME café: its own drawing, not a crop |

## Camera character (22 Dec review, taken)

The studio is symmetric and clean, like TV perfection. The office is asymmetric and shot past things, like being
watched. The hall is static and held, deadpan.

## The check (`studio_set_sheet_v1.py`)

For each crop it checks three things:

- **Signs:** whole or out. Sign boxes are measured by drawing the studio with and without the screens, plus the title band.
- **Faces:** clear of the caption zone (y > 720) and the rail (x > 470, y 380–860).
- **Halo:** the guest's head sits on the sun.

Planted faults:

- ST-C at (270, 607, 1.36) fails: the face is in the rail.
- (270, 480, 1.2) fails: three signs are cut and the face is in the rail.
- The crops on this page pass.

Faces come from seated stand-ins (planning, lesson 145). Once rigs or Gemini paints sit in the chairs, the check reads
their drawn heads.

## Open (Tomas)

- Lock this page.
- E02's shot table, 3a, says "slip 2: the halo behind Ruby", but the sun is only behind the guest. One of the two
  should change (an E02 call).
- The season-2 looks (S0.5) are not drawn. The marks hold for any rig at its home scale.
