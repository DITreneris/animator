# E04 *The First Contract*: board plan v1 (22 Dec)

Made from three parallel drafts (none decided): `e04-shot-list-v1.md` (G2: 29 shots, 32.0 s),
`e04-asset-inventory-v1.md` (34 needs: ready / adapt / missing), `e04-modules-spec-v1.md` (five season modules).

## Ready now
Kiosk plate A + staging v2; the locked CEO office V1 and its TV; the locked split hall; the twist cut
(`e04_motion_test_v5`, PASS 3/3); Father's close-ups (`reaction_library_v2`); the series pen (`sale.pen()`).

## Decisions that block the board (grill these first; recommendations from the drafts)
| # | Decision | Recommended | Blocks |
|---|---|---|---|
| D1 | Frame 0: a flash-forward cold open (the wrap from beat 5) or continuous? | flash-forward: frame 0 = beat 5's wrap, the loop closes through the crop | beats 1–5, the loop |
| D2 | Frame 0 content: the shoes only, or the card in hand too | shoes + the paper only; the tiny card comes in 1.2 | 1.1 |
| D3 | The baker is Benny (the library already paints him) | yes | every kiosk shot, order 15 |
| D4 | Who slaps the FIND sticker and when | Don, on his way out in 5.2 (a physical action); beat 8 keeps only the sheet's gold mark | beats 5, 8 |
| D5 | The Client "signs looking at Ruby" on the locked office set (TV behind his chair) | a reverse: over his shoulder to the TV, then his hand signing unread | beat 7, G5 |
| D6 | APPROVE is on what | the contract's own box, Don's fingertip (no new device) | beat 7, G4 |
| D7 | Father in the office in beats 6–7? | no: he arrives for beat 9 (the glass close-up) | 6–9 |
| D8 | The laptop's place (MENTIONS 0) | Pam's desk in the hall, seen in 9.1's background (no own insert) | beat 8, modules |
| D9 | The sticker: brand mark alone or + FIND | mark + FIND (one picture + one word) | modules |
| D10 | Don's face at the wrap: SHOCK (faces plan 119) or calm (concept v2) | calm, unblinking (concept; Don is sincere) | 1.2 |
Smaller (take the draft's default unless Tomas says otherwise): exit screen-left (5.2 → 6.1 same direction);
no EST push-in, no link shot; beat 4 keeps its reaction in the same frame; the LIVE caption under the TV;
floor events shot low with the floor above y 720 (HALL-W = the v5 camera).

## Missing, in board order
1. Benny's body and poses (Gemini order 15, sent 22 Dec) + Tomas's pick of 4 of his 48 cut faces.
2. A bigger bagel icon on the kiosk sign (one Gemini edit of plate A) — the IC frame (phone, sign, baker) needs it.
3. The passer-by (one design) and the phone 0 RESULTS screen (`s2_find_ui.py` on `of_ui`).
4. The contract strip's wrap and trail states (`s2_contract.py` from `sale.paper()`).
5. L10 "Want to be found?" voiced (not in the voice bank yet).
6. The Sales Bubble + the `pitch` place row on `docs/rules-bubbles.md` (written out in the spec, not applied).
Blocked elsewhere: Sofía's cuff stain and spoon match wait on E03; Don's faces 120–123 wait on PR #63 (local cuts exist).

## Order of work after the decisions
1. Still sheets of the five modules (one each, as the spec names them) → Tomas.
2. The IC frame and the frame-0 wrap as two real camera frames + two cold viewers (G2b).
3. The board: 29 shots as stills at 540 + 270 under the app mock → three cold viewers (G4) → Tomas.

## Hands (Tomas 22 Dec)
Don's and the Client's hands come from the Gemini examples in `characters/gemini_hand_examples/` (README names the
cells for G4, G5 and the pen handover); every agent brief and Gemini order for E04 points there.
