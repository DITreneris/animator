# Season 2 · Father's club with the TV (split set)

**LOCKED 20 Dec 2026** (Tomas: "good", after the v1b polish). Variant **V1**, two states of one set.

Sheets: `set_s2_club_warm_sheet_v1.png` (before E12), `set_s2_club_noir_sheet_v1.png` (from E12).
Code: `club_s2_v1.py` (the set, both states, the call), `club_sheet_s2.py` (the sheets).
  `python3 club_sheet_s2.py <ruby still png> <out dir>`

## What it is for

The screens of season 2 are one call network: Ruby's studio, the hall, the CEO cabinet and the club.
From this booth Father gives Ruby her special assignments, talks to the Client's cabinet, and gives
UptimeZ orders. Later Don's press conference on the human-versus-robot fight is broadcast from the same
club (a separate shot, see Open).

## Grill (20 Dec)

| # | Decision | Pick |
|---|---|---|
| 1 | The call rule | Both ends shown, each screen shows the other room, the same red **● LIVE CALL** band; whoever speaks looks up at the screen |
| 2 | Before/after E12 | One set, two states: warm Father's club, then PAM-CAT noir (D24, D26) |
| 3 | Where the TV hangs | Over Father's booth (split rules of the hall); Don's press conference is a separate shot in the same set |
| 4 | Noir light | The TV's cold light from above plus a warm table lamp from below; faces stay readable |

## The set (frame units 540×960 at 2×)

- Set B of the season-2 location pack (`location-pack/sets/B_Fathers_club.md`, `art/03_Club.png`): burgundy
  room, three downlights, the paired red neon, the buttoned velvet bench (`client_ps` VELVET, tufting of `booth_room`).
- TV: `split_s2_v1.tv`, outer frame x 70–470, top 125, hung on two rods over the booth.
  At 1080×1920: x 140–940 (74 %), y 250–712 (top 13.0 %, bottom 37.1 %).
- Bench top 392, table top 690 (brass trim, quiet panels on its front: the caption zone).
- Marks on the table edge (x, feet, scale): **1 Father** (262, 792, 0.86; the table hides him below the waist) ·
  **2 guard L** (92, 800, 0.70) · **3 guard R** (404, 800, 0.70, mirrored).
- Props: the brass lamp (186, 690), two glasses (262, 344).
- Faces in y 960–1200 at 1080, clear of the top bar and the rail (guard R's face at x 808 < 940).

## The two states

| | Warm (before E12) | Noir (from E12) |
|---|---|---|
| Room | lit, warm wash 10 % | dark |
| Bench top | a second red neon strip | **PAM-CAT** neon with cat ears, at 75 % (under the TV in the hierarchy) |
| Light | downlights | the TV's cold cone 0.18 (six soft cones, fades out at the brows), the lamp's warm glow 0.30, haze |

## The call (both ends)

- Club end: the TV shows Ruby's studio (a 16:9 of the studio end from y 486), band 15 % high so her chin shows.
- Studio end: the hero film's wide (`ruby_tv_hero_lib.ruby_wide("R01")`), Father in the booth on her set screen
  (`L.SCR` 556, 430, 384, 330), band 19 %, text right-aligned so her hair does not cover it.

## Review v1 → v1b (20 Dec)

Outside review picked V1 noir (8.6, "9.2 after fixes"). Fixed: cone −40 % and soft; faces out of the cone;
PAM-CAT −25 %; panels on the table front; Ruby's chin clear of LIVE CALL. Disagreed: the orange box and
the green line were the checks sheet's dead-zone marks, not in the frame. LOCK on camera, anatomy, furniture
and prop coordinates.

## Open

- Don's press-conference shot (a lectern by the stage, the other rooms' TVs showing it).
- Father's S2 look (S0.5); the lamp still touches guard L's elbow (props were locked by the review).
- Which episodes use the club calls; they could fill the Ruby gate's 10–12 (Tomas's call).
