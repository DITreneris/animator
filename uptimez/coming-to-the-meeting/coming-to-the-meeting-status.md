# Coming to the Meeting: where we are (temporary status, 15 Dec)

A working page, replaced at each stop. The record of every step is the ledger
(`coming-to-the-meeting-ledger.md`); the decisions are Tomas's picks recorded there. This page says what exists, what
is open and what comes next.

**Stage:** blocking done for the whole film; hands done for the three wipes (Gemini paints); **no animation** (the
animatic was stopped by Tomas, "stop animacija": not restarted without his word). Nothing rendered as film.

## The film, in order (39 s)

| # | Where | Shots | Time | Board | Hands |
|---|---|---|---|---|---|
| 0 | office | 0.1 Don asleep across the throne; Pam polishes his bald dome with the checked rag (the 0:01 joke) | 0.0–2.0 | office v5 | Gemini (G4), cut onto a clean base |
| 1 | building | 1.1–1.7 street door, lobby, the lift, Sofía left outside ("See you soon."), the guards and Father arrive on 6 | 2.0–16.0 | building v5 (`bld_blocking`) | canon rest; 1.1 and 1.5 Gemini; the invitation one cut-out everywhere |
| 3 | office | 3.1a forehead opens the glass door · 3.1b the duck · 3.2 the sweep over Don · 3.3 the bow over the machine · 3.4a the block + the hand behind the machine · 3.4b the double nod · 3.5 Pam wipes the machine · 3.6 the print on the glass at their head height · 3.6b Pam on the stool wipes it | 16.0–26.0 | office v5 | 3.5 Gemini (G6b, the thumb under); 3.6b Gemini (G3); 3.4b `rig_nod` |
| 2 | building | 2.1–2.5 Sofía and the Client ride up, J4 the fingers meet on 6 (Z), both arrive under Don's portrait | 26.0–38.0 | building v5 | J4 Gemini insert |
| K1 | office | E16's frame 0, unchanged | 38.0–39.0 | — | — |

The concept's budget was ~30 s; the office adds 11 s. Cuts if needed: 3.2 into 3.6, or a shorter 1.2.

## Done today (15 Dec)

- **The building's continuity:** check v2, 0 faults; board v5 committed and pushed (`1b852582`).
- **The office's blocking** v1 → v5 on E16's canon room (`src/bld_office.py`): the machine beat by bodies, not eyes
  (the guards' glasses carry no gaze), the full block on Pam, the threshold, the moon patch kept off people.
- **`rig_nod`** (`src/rig_nod.py`): a nod for any rig, Father's E15 method made general (the head drops at the neck, the
  face slides down under the hair, no tilt); depth as a share of the head (`micro`, `standard`; no `deep`: it read
  "shrinking / dozing"); md5 identical by default. Sheet `series/bld_nod_v1_sheet.png`.
- **The wipe** (one prop, one hold: the same checked rag in the same hand in 0.1, 3.5, 3.6b): coded attempts stopped
  after three rounds and six cold viewers (the staging, not the rag); the hand and rag are Gemini paints on work frames
  I prepare, cut out as one piece (`src/bld_hands_patch_tool.py`).
- **The door gag:** the forehead opens the door, the print at a giant's head height, Pam on the canon step stool.

## Open (for Tomas)

| | |
|---|---|
| Pam's line in scene 3 | none (his pick: she wipes in silence); the concept's "Tomas writes it" is closed |
| Father's line to Sofía (1.4) | still Tomas's |
| Motion | the wipe's stroke (the cut-out moves with the wrist), the nod's timing, the duck: only a 30 fps test shows them; waits for his word |
| The guards' clasp | no canon row; Noir 5's `guard_clasp` is the candidate |
| Frame edges | 3.6 the back guard's elbow, 3.6b Pam's far shoulder touch the edge (CAST) |
| Sharper Gemini sources | G1/G4/G5/G6 (0.1, 3.5) came shrunk to 941 px: the originals would make the hands sharper |
| Canon | `rig_nod` lives in animator only: a canon row in DITreneris/uptimez is his call; a "wipe with a cloth" row (Gemini insert, like `sheet_hold`'s) likewise |
| Not committed | the office work, `rig_nod`, `dh_cast`'s opt-in face slide, the Gemini kits and cut-outs (the boards and sheets are ignored by git) |

## Next, in order (each on his word)

1. Commit and push the office work on `uptimez-coming-to-the-meeting`.
2. The frame-edge fixes (3.6, 3.6b).
3. A 30 fps test of the office beats (3.3–3.6b) at 540, no sound, to judge the wipe, the nod and the duck in motion.
4. Cold viewers on the whole board (G4: four of five beats told back).
5. The animatic of the whole film, when he restarts it.

## Where things are

| What | File |
|---|---|
| Office shots, order, boards | `src/bld_office.py` → `series/bld_office_v5_board.png`, `coming-to-the-meeting-office-v5.md` |
| Building shots | `src/bld_blocking.py` → `series/bld_blocking_v5_board.png` |
| Silhouette tests | `src/bld_office_sil.py`, `src/bld_wipe.py`, `src/bld_nod_sheet.py` |
| The nod | `src/rig_nod.py` (+ `dh_cast.GUARD_FACE_DY`, opt-in) |
| Gemini work frames, picks, cut-outs | `gemini/wipe_*_work.png`, `gemini/hands_<shot>_{gemini_v*,patch,final}.png` |
| Decisions and every step | `coming-to-the-meeting-ledger.md` |
