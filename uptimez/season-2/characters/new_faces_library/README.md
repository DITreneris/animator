# The new faces' face libraries (22 Dec)

Tomas sent eight Gemini sheets on 22 Dec, two per person. Each sheet has 24 heads, 6 × 4, on a transparent ground. The sheets are kept in `gemini-orders/s2-new-faces/14c_sheets/` as `14c_<name>_1.png` and `_2.png` (01–24 come from sheet 1, 25–48 from sheet 2).

`../new_faces_cut.py` cuts them on their alpha channel into `<name>/01.png` … `48.png`. Each face is a 320 px square, transparent, and centred. Numbering follows the sheet order, then row by row.

`contact.py` builds one numbered contact sheet per person (`<name>_contact.png`). Each cell shows how closely its head outline matches cell 01 (IoU). Every cell scored 0.94 or more, so no head shape drifts.

| Person | Sheets | Faults |
|---|---|---|
| Benny | 14c_benny_1, _2 | 19–24 sit a little smaller in their cell (IoU 0.94). The face is the same, so this is the cutter's scaling, not a different head |
| Dr. Otto | 14c_otto_1, _2 | none |
| Mr. Vale | 14c_vale_1, _2 | the head only, with no scarf or neck. Many cells (13, 14, 34–36, 43–45) have big round eyes, not his heavy lids: use them only for shock |
| Flora | 14c_flora_1, _2 | **01–24 have a faint pink halo above the scarf.** Use 25–48 first |

**Off-style cells, not for the episodes** (emoji tricks the series does not use):
- Flora: 19 stars, 20 hearts, 22 spirals, 23 green sick
- Dr. Otto: 43 sparkle eyes, 48 spirals
- Benny: 42 spirals
- Tears and drool on all four: Benny 39, 47, 48; Dr. Otto 44, 45; Flora 21, 44; Vale 18

They stay in the folder but are never picked.

## The four sale faces (proposed, `sale_faces_picks_v1.png`, waiting for Tomas)

| | neutral | Don appears | the sale | APPROVE |
|---|---|---|---|---|
| Benny | 01 hopeful | 21 lights up | 11 excited | 12 laughs, eyes shut |
| Dr. Otto | 01 the smile, sparkle | 27 eyes down at the mouth | 07 "Open." | 08 the widest grin |
| Flora | 27 kind | 35 spots a mess | 42 fixing, tongue tip | 30 relief, eyes shut |
| Mr. Vale | 25 heavy lids, brow up | 27 looks away | 45 hidden worry | 29 eyes up, flat mouth |

All of them read at 64 px. The rest of each library is there for reactions: Don's face library works the same way (D79).

Not committed (review sheets, rebuilt by `contact.py` and the scripts): `*_contact.png`, `sale_faces_picks_v1.png`, `season_scenes_faces_v1.png`.
