# The Big Bang (E17): assets v1 — what exists, what must be made

Same purpose as [`../season-2/season-2-assets-v1.md`](../season-2/season-2-assets-v1.md): so agents
and people know where to look and what is missing, before anyone draws. Built against
[concept v4](the-big-bang-concept-v4.md) §4. **Paper only.**

Key: **have** = in the repo, reusable as it is · **paint** = a Gemini paint on this shot's work
frame with the character's shared prompt · **draw** = new code or a new prop sheet, Tomas approves
the sheet before it enters a shot · **decide** = waits on a pick.

---

## 1. Sets

| Asset | State | Where |
|---|---|---|
| The Blueprint room, 9:16 view | **have** | `the-blueprint/bp_set.py` via `pt_room`, as E16 uses it |
| Cameras W · R · T · L · E · D (+ LL-b) | **have** | E16 `the-review/` cameras v3; D is *Saved to Cloud*'s `CAM_DESK`, locked |
| Night grade v6 | **have** | E16, locked 15 Dec ("do not raise day again for this episode") |
| The landing outside the glass door | **have** | `series/bld_rooms_v2_landing_office.png`, `bld_rooms_v2_landing_office_med.png`, `series/building-set.md` |
| Soot / smoke pass over the room | **draw** | new layer; register (D11): soot and smoke, nothing graphic, an absence and never a body |

## 2. Props

| Prop | State | Note |
|---|---|---|
| Gold throne, crown, REVIEW · TOMORROW card | **have** | E16. The $49,999 tag stays off (13 Dec) |
| Tape line | **have** | E14 |
| Coffee machine + its dial + steam | **have** | E16 props v2 (the machine on its own dial, steam B) |
| $80 COFFEE MACHINE REPAIR · UNPAID invoice | **have** | E16 5.4, *Daddy's Home* look |
| Father's folding chair, 3 states | **have** | E16 props v2; the chair gag was cut from E16, so it is unspent |
| Report strip, 5 states | **have** | E16 |
| HR card (POSITION VACANT) | **have** | E16 |
| PAM mug | **have** | E15 / E16 |
| Don's portrait, gold frame | **have** | `series/bld_asset_don_portrait.png`; in the prequel at 1.7 |
| **The offer sheet** — rolled · flat · reverse (blank) · signed APPROVED | **draw** | the one new prop. Its own sheet (the thing, its black silhouette, at full size and 270 px) before any shot |
| Burnt tape (a gap where the line was) | **draw** | new state of a known prop → its own sheet (10 Dec rule) |
| Scorched REVIEW card | **draw** | new state → sheet |
| Destroyed machine | **decide** | only if the loop closes on the machine (D4') |
| Wall socket + plug | **decide** | only if the robot reaches for it (D13); small, drawn in code |
| Black ribbon on the portrait | **decide** | only if the ribbon is hung inside E17 (D12-C); otherwise it is season 2's |
| Fire extinguisher | **decide** | only with D14; Pam **G10** is the pose, the prop is in that cell |

## 3. Characters and rigs

| Who | State | Note |
|---|---|---|
| Don, Father, Pam, Sofía, the robot | **have** | canon rigs; a new film calls `canon_hands.setup()` and gets the current edition |
| The Client | **have** + opt-in | `ctm_big_hands.install()` for `client_hands`; his front-walk **cycle B** is canon (16 Dec) |
| Sofía's look | **have** | E16's CEO suit; one jewellery set everywhere (16 Dec) |
| Mom | **decide** | out, as in E16, unless D5 reopens it |

## 4. Hands and poses — by library cell

Full table in concept v4 §4. Summary of what has to be made:

| Need | State | Source |
|---|---|---|
| Client's mug hands, hanging hand | **have** | row "Mug on a finger", `client_gemini/` |
| Sofía's HR card hands | **have** | row `sofia_hands`, the 2.5 / 6.8 cut-outs |
| Father's sheet-by-the-corner insert | **have** | row `sheet_hold` (insert), `father_gemini/` |
| Don reading, held keys | **have** | Don **D** sheet + `sheet_hold` |
| Father's chair grip | **have** | Father **D** sheet; if it does not read at film size, the move happens in the cut |
| Client's point at the machine | **have** | Client **D** sheet |
| **Don signs** (0:50) | **paint** | Don **E1** → paint on the work frame |
| **Father pockets the $80** | **paint**, D10 | Father **A11** |
| **The robot's gripper at the socket** | **paint**, D13 | robot **F2** as reference |
| **Pam with the extinguisher** | **paint**, D14 | Pam **G10** |
| New canon rows | **none** | nothing in this film opens a row |

Libraries: `DITreneris/uptimez` `docs/cast-pose-library-v1.md`, sheets in
`the-blueprint/rough_work/pic_hands/<who>_gemini/library_v1/`. A library cell is **not** a canon
row: a film either finds its row on the rules page or paints it on its own work frame first. The
page's own limits (no text in a cell, no real characters, no hand over the eyes in a reaction shot,
no second person) are not copied into the film.

## 5. Code

| Piece | State |
|---|---|
| `src/bb_scenes.py` — the one source for script, board and film | **draw** |
| `bb_hands` adapter (the film's own job lists and rig hooks only) | **draw** |
| `canon_enforce.setup()` in every new drawing script | required by `uptimez/CLAUDE.md` |
| Gates: set, speech, props, grounding, arms, loop, motion | **have**, wired per scene |
| Canon edition | current (`setup()` with no edition: a new film) |
| `ctm_big_hands.install()` for the Client | **have** |

## 6. Sound and voices

| Piece | State |
|---|---|
| Don `am_onyx`, Sofía `af_bella`, Pam (audition), the robot pitched and filtered | **have** |
| The Client's voice B, the gruff one | **have**, E9 |
| Dry voices, room tone only | the series rule |
| The blast | foley only. **No gag rests on sound** (28 Nov); the silence after it carries the beat |

## 7. What blocks the build

1. **E16's master.** Nothing here is drawn before it, and E16 **as built** is re-read at that point (lesson 251).
2. **E16's keep-list:** `6.9b` (the needle in the red) and `3.6` (the tick, only the Client's head turns) must survive script v9. With opening **E** the reflex is planted inside E17 as well, so 3.6 stops being load-bearing.
3. **Picks:** D1 (opening), D4' (loop pair), D10, D11, D12, D13, D14, and Pam's line.
4. **`e17-parked-gags.md`** rows 1–2 (the sinking throne, the chin-slip) still say *parked*; they are **retired** (concept v2 §1).
