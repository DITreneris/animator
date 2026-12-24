# Neighbourhood NPC walkers (season 2; Gemini order 31, 23 Dec)

Reusable passers-by. First use: E04 2.1, the Invisible Customer (the waitress walks past Benny's wave, eyes on her
phone). Picked take: `src/31_take2.jpg` (Tomas: "the best ones": clean cut on every row, the waitress's nose ring
reads, the yoga teacher's purple mat separates from her lilac jacket; take 1's lilac jacket leaked into the ground).

| Folder | Who | Frames |
|---|---|---|
| `waitress/` | Gen Z waitress of the vegan café Downtimes, about 22: teal hair, nose ring, ear piercings, green apron, tote bag | `walk_L_01..04` (to the left), `walk_R_01..04` (mirrored) |
| `yoga_teacher/` | yoga teacher, about 35, tense, in a hurry: bun, lilac jacket, purple mat, frown at the phone | same |
| `mustard_man/` | quiet man, about 45, mustard jacket, flat cap: the plain NPC who must not steal a scene | same |

Frames: contact, down, passing, up. One scale per person; every frame on a 600-px-tall canvas with the feet on the
bottom row, so a walk is placed by its foot point and the head bobs by itself. RGBA, 256 colours. Built by
`build_npc_walkers.py`; `contact_v1.png` shows all 24. Mirrored right walks hold the phone in the other hand.

Character sheets (turnaround and faces) per person: order 32a–c, prompts in `../../gemini-orders/32_npc_sheets.txt`.
Open: names; who passes in E04 beat 9.

**32a waitress, 23 Dec: picked `waitress/sheet_32a_picked.jpg`** (take 2): no drawn ground line or shadows (cleaner to
cut), the annoyed face is a side-eye eye-roll (fits ignoring Benny). Take 1 in `src/32a_take1.jpg`.
**32b yoga teacher, 23 Dec: picked `yoga_teacher/sheet_32b_picked.jpg`** (take 2): the same layout as the waitress
(16:9, front-on faces, a neutral standing front pose, no phone). Take 1 kept as `sheet_32b_alt_phone.jpg`: three
standing poses with the phone in hand, useful as extra poses.
**32c mustard man, 23 Dec: picked `mustard_man/sheet_32c_picked.jpg`** (take 1): the dark grey undershirt matches his
walk frames (take 2 painted it blue; kept in `src/32c_take2.jpg`).

## Crowd (Tomas's four sheets, 23 Dec): `crowd/<name>/walk_L_01..04`, `walk_R_01..04`
Twelve more passers-by, drawn walking both ways (cells 1–4 left, 5–8 right; not mirrored). Built by `build_crowd.py`
(border flood fill, so light props inside outlines don't leak; enclosed ground pockets removed);
`crowd_contact_v1.png` shows all 96 frames. Sources: `src/crowd/crowd_sheet_1..4.jpg`.
`cap_guy`, `burglar` (mask, loot bag), `mobster` (pinstripe, briefcase: keep apart from Father's bodyguards),
`pink_sweater_girl`, `green_coat_woman`, `red_coat_woman`, `blonde_trench`, `gym_guy`, `baby_mom`, `businessman`,
`hipster`, `biker`.

## Working names (Tomas 23 Dec: in the docs only, never on screen)

| Folder | Name | Who |
|---|---|---|
| `waitress/` | **Zoe** | Gen Z waitress of the vegan café Downtimes; E04 2.1 and beat 10 (back the other way, a takeaway cup: needs a walk_R sheet with the cup) |
| `yoga_teacher/` | **Mira** | the nervous yoga teacher of 35; E05 run 2 |
| `mustard_man/` | **Mr. Mustard** | the quiet man in the mustard jacket; E05 run 2 |

## Zoe with a takeaway cup (order 34, 23 Dec): E04 beat 10

`waitress/cup_walk_R_01..04` (walking right, the cup in the hand that held the tote strap) and mirrored `cup_walk_L_01..04`,
cut by `build_zoe_cup.py` from `src/34/34_take1.jpg` (picked: white gutters; take 2 has framed cells). The drawn ground line
and the cool lavender floor shadows are erased first; small enclosed holes (sneaker highlights) are filled.
