# Hands: one screen (read this before any hand / arm / phone / grip)

Agents forget the canon when they copy the nearest episode drawer. This card is the on-ramp. Details live in [`../docs/rules-hands-and-phones.md`](../docs/rules-hands-and-phones.md). If this card disagrees with that page, **that page wins**.

## Do this, in order

0. **Look first: many hands are already made, by Gemini, not by code** (Tomas 19 Dec: "padarėm daug rankų ir client ir
   dad, visos yra sugeneruotos su gemini"). Before drawing any hand of the Client, Father, the guards, Sofía, Don or Pam:
   ```bash
   python3 ../tools/canon_sync.py --behind      # this repo's copy of the rules page must be uptimez main's (exit 1 = --pull first)
   ```
   then read, in this order:
   - the Gemini rows in the job table: `guard_clasp`, `client_hands` (the Client at rest: one hand hanging, one in the
     pocket), `sofia_hands`, "Mug on a finger" (the Client's hook and hanging hand), `sheet_hold` (insert: Father's
     invoice). Cut-outs and code: `src/ctm_big_hands.py` (`install()`, opt-in), `coming-to-the-meeting/gemini/`
     (`client_hands_cut.png`, `guard_clasp_cut.png`, `sofia_hands_cut.png`), `src/rv_board4_hold.py`, `src/rv_board4_act5.py`;
   - the pose libraries (DITreneris/uptimez `docs/cast-pose-library-v1.md`, `docs/sofia-pose-library-v1.md`; sheets in
     uptimez `the-blueprint/rough_work/pic_hands/<who>_gemini/library_v1/`): Father A–D + fix, Don, Pam, Sofía, the
     Client D, the guards D, the robot. A cell is a reference, not a row;
   - a pose not cut out yet: Gemini paints it on the shot's own work frame with the character's prompt
     (`father_hands_prompt.txt`, `client_sheet_D_edit_prompt.txt`, ...) and it is cut out against the same frame drawn
     without the rig's hands (`ctm_big_hands.py`'s method). Coded hands (`quiet` v8 at male width) on the Client, Father
     or the guards read "long and thin", "two pink balls": that is why these rows exist.

1. **Open the job table** in `docs/rules-hands-and-phones.md` (section Jobs).
2. **Name the row** (`quiet`, `pinch`, `phone_grip`, …). Reply with that row before code.  
   - Not in the table → **stop**. Add the row there (silhouette test) first. Do not invent ovals.
3. **One way in for new work:**
   ```python
   import canon_enforce as ch
   ch.setup()                 # current edition; or setup(edition="2026-12-10") for a pinned film
   ch.job("pinch")            # fails if the name is not a table row
   ```
   `setup()` arms **STRICT**. After that, `hands_ps.draw` / grips / `cartoon_hand` / canon drawers (`wrap_palm`, …) refuse work until setup is live again. `teardown()` clears STRICT (V44-off / opt-out still works). Call `setup()` again before more canon draws.
4. **Still first.** Full size + 270 px crop of the hand. Then a render. Then the picture gate: `canon_picture.check(...)` on every new still (or episode `picture_pass` / 16:9 `--grips`; plant must fail). A green name-gate or `uz_check` limbs is **not** a hand pass.
5. **Do not** grep `docs/lessons.md` for a hand shape. **Do not** write an episode hands file. **Do not** import `hand_lib_*` or leave `client_ps.hand` / kit balls / `of_cast.cartoon_hand` for a new shot.
6. **A held prop: every shot or none.** Before changing a hand that holds a prop, list every shot with that prop from the film's hand-jobs table and change all of them through one function (15b: `da_minutes.py`); the prop follows the hand, on along the forearm. Show the set on one sheet. Say first if an approved frame changes (lesson 293).

## Frozen films

Shipped films keep their drawing. They never call `canon_hands.setup()` (and never import `canon_enforce`); `hands_ps.STRICT` stays off. Do not “upgrade” them as a side effect.

## Checks that must stay red when broken

```bash
python3 ../tools/canon_sync.py                  # locked copies match uptimez/canon.lock
python3 canon_enforce.py                        # from src/: STRICT / teardown / bypass plant
python3 canon_hands.py                          # left-right / missing-hand plants
python3 canon_picture.py                        # picture gate: Pam pass; kit-ball + skin-ball plants fail
```

`./build.sh` runs `canon_sync` before builds. `--pull` also runs `canon_hands.py` and `canon_picture.py` self-tests.
