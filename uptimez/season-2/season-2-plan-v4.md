# Season 2 (*On the House*) · production plan v4 (21 Dec 2026, evening)

> **History (2 Jan 2027):** §1–2 ("where we are", the order) are done. How a film is made now: [`FILM-PROCESS.md`](FILM-PROCESS.md); state and order: [`README.md`](README.md).

Paper. **v4 keeps plan v3's eight rules** (no new device before E02 has a board; the load rule; the secrets ledger;
the season sheet as the one place; STORYLINE v4; looks first; the E01 → E02 handoff; picks written before the next
grill). It records what changed today and adds a season 2 **process addendum** (§4) and a **reuse list** (§3).

## 1. Where we are (21 Dec)

| Done today | Where |
|---|---|
| **E01 *Breaking* v1 released**, tag `uptimez-s2e01-v1` (frozen) | `episodes/01-breaking/e01-breaking-production-v1.md` §9 |
| Balance grill D69–D77, D78 (no hand through the TV), sheet v2 with no overloads, ledger S12 | concept v4, `season-2-sheet-v2.md`, `secrets-ledger-v1.md` |
| Reaction framing through the office glass, approved | `split/reaction_glass_v2.py` |
| **The twist device, proven**: E04 tests v1–v5; eye-only reactions failed twice; the eyeline cut passed 3/3 | `split/eyes-plan-v1.md` §8–10, `episodes/04-first-contract/e04_motion_test_v*.py` |
| Voice bank (3 kept takes from E01), **music bank** (3 E17 beds) | `voice-bank/`, `music-bank/` |

| **Looks and libraries (21-22 Dec)**: no badges (D81), wardrobe plan (D80), Gemini orders 01-12; Don's faces 120-123 (PR #63); **Sofía's library v3**: hands 201-248, faces 300-371 + 500-510 (set B), CEO and seated looks; Don club manager, Client ring (PR #64) | `gemini-orders/`, uptimez `docs/sofia-library-v3.md` |
| **Sofía's season in faces** (D82): her arc the mask → seeing → owning, 29 key beats, arc faces once, base faces free | `sofia_season_v2.py`, `sofia-season-plan-v1.md` |
| Don's faces distributed over the season (D79) | `don_faces_season_v2.py`, `don-faces-season-plan-v1.md` |

Waiting on Tomas: the throne height and E08 setup sheets ("tinka"); the Sofía and Don S2 look sheets ("tinka", to be redrawn with the Gemini hands and faces first); PRs #61, #63, #64; Gemini orders 06 (Ruby Fight Night), 07 (Pam E18).

## 2. The order from here

| Step | What | Output | Stop |
|---|---|---|---|
| 1 | **E04 v5 cold test**: **done 21 Dec, PASS** ("he saw it" 3/3; notes: a person checks the eye direction on a phone, more of her arm in the eyeline, the spoon strike) | eyes plan §10 | — |
| 2 | **E01 → E02 handoff list** (plan v3 §3), now that E01 is frozen | `episodes/02-risen/handoff-from-e01.md` | Tomas |
| 3 | **STORYLINE v4** season 2 section + CANON.md rows (chair D, chair L, the split sets, the ring, **the twist cut**) | `DITreneris/uptimez` | Tomas |
| 4 | **Season looks S0.5**: decided (hybrid rigs, D79, D82), libraries in (21-22 Dec). Left: the S2 look sheets redrawn with the Gemini hands and faces on the rigs, at 540 and 270 px | `characters/look_sheet_*` | Tomas ("tinka") |
| 5 | **Reaction library v1** (§3 row R1) | sheet | Tomas |
| 6 | **E02 to a board** (process v1 stages 1–5 + §4 here), the dialogue pilot | E02 board + 3 cold viewers | Tomas's stops |
| 7 | The enablers by first need (plan v2 §5), each a still sheet first | sheets | per sheet |

## 3. What we can make now from what exists (reuse list)

Each row is made from code or keys already in the repo; nothing new is designed.

| # | Asset | Made from | Unblocks | Blocked by |
|---|---|---|---|---|
| R1 | **Reaction library v1**: Father and the Client, close-up through the glass, ON / TO / BACK / JUDGMENT (lids) | `e04_motion_test_v5` (`father_close_v2`, `glass_over`), `client_ob` | twists E04, E06, E09, E14 | — |
| R2 | Pam's "I saw it" close-up (E14 twist) | the Pam rig + R1's framing | E14 | — |
| R3 | Sofía's "I saw it" (E11, E15) | her S2 look | E11, E15 | step 4 |
| R4 | **One eyeline function**: a twist's EVIDENCE shot from a camera, the consequence and a piece of the person, the window frame | `e04_motion_test_v4.pov`, eyes plan §9 | every twist | — |
| R5 | The eyeline shots E06 (the blank page in Don's hand), E09 (Don, the memorial portrait: `fs_storyboard`), E14 (the Client shadowboxing at the TV) | R4 + the sets | E06, E09, E14 | E14 needs the TV picture (concept §7) |
| R6 | **Loop-ready beds**: each E17 bed cut inside its `body` with a crossfaded join, plus a 10 s sting from its strongest bar | `music-bank/` | every board's talking cut | Tomas's "use" picks |
| R7 | **The line bank voiced**: L1–L15 into the voice bank, scored alone and under a music-bank bed | `voice-bank/voice_bank.py`, `music-bank/` | E02 onward | the voice sheet (Q10, parked until the E02 board) |
| R8 | The cover template for E02 on | `cover_e01_v2.py` | every release | — |
| R9 | The ring for E13 from *Office Noir 3* (`_ring_with_wall`, `_wall_crowd`) in season light on the Pam-Cat floor | `film_on3_v34.py` | E13, E16, E17 | a still sheet first |

## 4. Process addendum, season 2 (to fold into `series/production-process.md` when Tomas agrees)

| Stage (process v1) | Added for season 2 |
|---|---|
| 0 Start | **Ask the banks first**: voice bank (a line voiced before?), music bank (a bed for this?), reaction library, line bank. Reuse before making. |
| 1 Script | A twist beat is written as **ACTION → NOTICE → EVIDENCE → JUDGMENT** and checked against the secrets ledger (4 questions). |
| 4 Scene file | The twist is **four shots**: wide (the act) → the watcher's close-up through the glass (on her, the pupils drop) → his eyeline through the window (the consequence + a piece of the person, framed from where he stands) → his close-up (still down, back to her, lids lower). The second close-up is never a copy of the first. Hard cuts, no camera moves, no sound effect on the reaction. |
| 4 / 5 Eyes | **Eye gate**: the pupil stays inside the white (a band of white between pupil and outline); a reaction is read in a close-up (face ≥ 1/3 of the frame width), never in a two-shot at feed size. |
| 6 Motion tests | A new **device** is tested in motion before its board: **three** cold viewers on 4 and 8 fps sheets with direct questions ("whose view is this shot", "did he see it, how can you tell"). The same misread after two fixes: change the cut, not the drawing (E04: eyes v1–v2 failed, the eyeline cut passed). |
| 8 Rough cut | Music from the music bank: a bed cut inside its `body`, a crossfade at any join, levels matched in the mix (CLAUDE.md G5). Speech scored under the film's own mix (voice bank README). |
| 10 Reviews | As before (OK / partial / fail / disagree, what correlates, which points undo Tomas's picks); a review point that undoes a rule Tomas set is kept out unless he says so (21 Dec: the sleeve stays). |
| 12 Close | **Feed the banks**: kept voice takes to `voice-bank/`, beds used to `music-bank/index.json` (`use`), reaction rows and eyeline shots to the library. |

## 5. Parking list (unchanged from v3)

The SHOULD / COULD gags N15–N21; bank payoffs L1, L5, L13, L15; the voice sheet (Q10); throne polish (declined).
