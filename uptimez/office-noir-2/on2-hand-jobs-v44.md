# Office Noir 2 v44: hand jobs (7 Dec), step A

Canon: `docs/rules-hands-and-phones.md` §0 step 0 (one table before any hand is drawn: shot, who, which hand, job, row). **Approved by Tomas, 7 Dec 16:20.** Exceptions (D2 the shipped beckon, D4 props over an eye) apply where the shot reads and looks right; they are judged on the still. D1: `canon_hands.setup()` for the whole of v44 (Tomas, 16:2x). D3: silhouette tests for all four (glove over the mouth, the blower diagonal in one hand, the wrap from behind, the coin from the claw). Step B: a new `src/on2_picture_pass.py` on the principle of `rv_layouts.picture_pass`, with the glove colour, planted fault first.

**Sources:**
- the script (v6 shot list, v7 changes);
- the v43 frames (V44 off);
- the code inventory `on2_hands_code_inventory_v44.md`, used only for what code draws the hand now.

**Map:** `on2_hand_jobs_v44_map_1.png` (1.1–5.7) and `_map_2.png` (5.9–8.7). Each shot's middle drawing is marked; the circle numbers are the **ID** column.

## Columns

- **Side:** L or R, as seen on screen.
- **Now (v43):** what draws that hand today.
- **Row:** the canon row and its function.
- **Status:**
  - **OK**: already that row.
  - **SHIPPED**: an old `hands_ps` shape that v43 shipped. The canon lets shipped shots keep it; Tomas decides.
  - **FIX**: a non-canon hand or a second hand on the wrist.
  - **NEW**: no row exists. Needs a silhouette test (§0 step 2) before code.
  - **EXEMPT**: the robot's claw.
- **Not logged:** a hand visible in the frames that the code spy did not log. Shots with such hands need the picture check in step B.

## Table

| Shot | ID | Who | Side | What the hand does (script / frame) | Now (v43) | Job → row | Status | Note |
|---|---|---|---|---|---|---|---|---|
| 1.1 | – | – | – | no hands | – | – | – | |
| 1.2 | 1–4 | Gangsters (Client rig, small, in the alley) | – | standing by the door, firing | `client_ob` own hands | quiet; a gun is a handle (`handle_grip`) | DONE in code (v44), awaiting Tomas | rig hook → canon (`rv_hands.CLIENT_CANON` way); whether they hold guns to be seen at full size |
| 1.2 | 5, 6 | Sofía | L, R | arms down by her hips | `hands_ps` quiet, glove | at rest → `quiet` | OK | |
| 1.2b | – | – | – | face only | – | – | – | |
| 2.1 | 1, 2 | Sofía (from behind) | L, R | hanging, the wrap over her forearms | quiet, glove | from behind, hanging → `quiet` (thumbless) | OK | thumb side check (`hands_lr`) |
| 2.3a / 2.3b | 1 | Sofía | L | fist on her hip | fist, glove | fist on the hip → `fist` | OK | |
| 2.3a / 2.3b | 2 | Sofía | R | holds the compact up beside her face | quiet, glove (the compact sits on a resting hand) | holding an edge → `clutch` (`canon_hands.clutch`) | FIX | compact overlaps her eye (2.3b) and the hand is at the cheek (phone-call misread): see D4 |
| 2.2 | 1 | Sofía (insert) | R | holds the compact; the mirror | grab, glove | holding an edge → `clutch` | FIX | `grab` does not read side-on; the long forearm from the bottom edge should be a wrist stub (close-ups rule) |
| 2.4 | 2 | Sofía | L | at the tube clutch under her arm | quiet, glove | holding an edge → `clutch` | FIX | |
| 2.4 | 4 | Sofía | R | hanging | quiet, glove | `quiet` | OK | |
| 2.4 | 1 | Shadow | R | the lit hand with the watch reaches past her to the clutch | ellipses (palm + 2 fingers) | reaching → `palm` | DONE in code (v44), awaiting Tomas | watch on the wrist |
| 2.4 | 3 | Shadow | – | his rig's own hand | `client_ob` own hand | quiet or none | DONE in code (v44), awaiting Tomas | is it a second hand on the same arm as ID 1? Check in B |
| 2.5 | 1, 2 | Sofía (tiny, in the mirror) | L, R | running | quiet, glove | `fist` (running) | OK | |
| 2.6 | 1, 2 | Sofía | L, R | running | fist, glove | `fist` | OK | |
| 3.1 | 1, 2 | Pam | L, R | leaning on the broom, both hands on the handle | kit ball ×2 + ellipse (3 layers) | stick → `wrap_palm` ×2 | DONE in code (v44), awaiting Tomas | |
| 3.1 | 3 | Sofía | – | running past | fist, glove | `fist` | OK | |
| 3.2 | 1, 2 | Pam | L, R | one sweep | 3 layers each | `wrap_palm` ×2 | DONE in code (v44), awaiting Tomas | |
| 3.2 | 3 | Detective | L | the wrap hangs from his hand | base rig ball + overlay ball + 2 ellipses | a hold that must read → `wrap_palm` | DONE in code (v44), awaiting Tomas | drawn twice in code (`don_on._base` draws the base rig's arms, then the coat's arms over them, same pose and place; not visible); v44 uses the coat's arms' ends |
| 3.2 | 4 | Detective | R | the magnifying glass | ball + ellipse | stick / handle → `wrap_palm` | DONE in code (v44), awaiting Tomas | same |
| 3.3 | 1 | Detective (insert, edge) | R | his fist on the glass's long handle | fist (v2) | `wrap_palm` on the handle; wrist stub out of the edge | DONE in code (v44), awaiting Tomas | a fist beside a thing reads "glued" |
| 3.4 | 1, 2 | Pam | L, R | broom | 3 layers | `wrap_palm` ×2 | DONE in code (v44), awaiting Tomas | |
| 3.4 | 3 | Detective | L | the wrap (from the front, then from behind, swinging) | ball + ellipses; from behind ellipse 1690 | `wrap_palm`; from behind: `fist`, the wrap out of its bottom (new row, 7 Dec) | DONE in code (v44), awaiting Tomas | C test 3B |
| 3.4 | 4 | Detective | R | the glass | ball + ellipse | `wrap_palm` | DONE in code (v44), awaiting Tomas | |
| 4.1a | 1 | Sofía (from the left edge) | R | drops the coin, open hand | palm, glove (then grab) | let go → `palm` | OK | `palm` is v2 unless `setup()`: D1 |
| 4.1a / 4.1b / 8.4 | – | Robot | – | claw | kit ball / claw | – | EXEMPT | |
| 4.1b | 2 | Sofía | R | hanging | quiet, glove | `quiet` | OK | |
| 4.2 | 1 | Sofía (insert, from the top edge) | R | takes the coin back from the claw | grab, glove | small thing taken from a holder → `pinch` (new row, 7 Dec) | FIX | C test 4A |
| 5.1 | 4 | Sofía | L | fist on hip | quiet / fist, glove | `fist` | OK | |
| 5.1 | 6 | Sofía | R | hanging | quiet, glove | `quiet` | OK | |
| 5.1 | 1, 8 | Rich hands (white cuffs, from the dark) | – | push fans of notes and coupes at her | ellipses (palm + 2 fingers) | notes → `clutch`; coupe stem → `wrap_palm` | DONE in code (v44), awaiting Tomas | wrist stub out of the dark, cuff on it |
| 5.1 | 2, 3, 5, 7 | Guests (Client rig silhouettes) | – | standing in the dark | `client_ob` own hands | `quiet` | DONE in code (v44), awaiting Tomas | rig hook → canon |
| 5.2 | 3 | Sofía | R | holds the fan of notes in front of her face | fist, glove | `clutch` on the notes' edge | FIX | the notes over her eyes are the gag (D4) |
| 5.2 | 2 | Sofía | L | low | quiet, glove | `quiet` | OK | |
| 5.2 | 4 | Detective (from behind, bottom) | R | holds the glass up | fist (v2) | `wrap_palm` | DONE in code (v44), awaiting Tomas | |
| 5.2 | 1, 5 | Rich hands | – | as 5.1 | ellipses | as 5.1 | DONE in code (v44), awaiting Tomas | |
| 5.3 | 1, 2 | Sofía | L, R | arms down at the bar | quiet, glove | `quiet` | OK | |
| 5.3 | 3 | Bartender | R | pours from the bottle | fist (v2) | bottle neck → `wrap_palm` | FIX | his other hand (polishing, the glass) not logged |
| 5.4 | 1 | Shadow (insert, left edge) | R | slides the napkin, cuff and watch | ellipses | flat on the napkin → `palm` | DONE in code (v44), awaiting Tomas | wrist stub from the edge, watch on the wrist |
| 5.5 | 2 | Sofía (insert, over the shoulder) | R | finger counts the bays, stops on the L | point, glove | down, in an insert → `point_t` | FIX | |
| 5.5 | 1, 3 | Sofía (close) | L, R | at her sides | quiet, glove | `quiet` | OK | |
| 5.6 | 1 | Sofía (insert) | R | writes with the lipstick | fist, glove | pen → `pinch` | FIX | |
| 5.7 | – | Sofía (glove at the edge) | R | slides the napkin back; hand leaves | v44 change `palm` (not logged) | `palm` | check | v44 change made before this table |
| 5.9 | 1, 2 | Sofía | L, R | hanging | quiet, glove | `quiet` | OK | |
| 5.9 | 3, 4, 5 | Detective | L, R | the glass held up to his eye | fist on the handle (3) **58 px from his wrist (4)**; ball + ellipse (5) | `wrap_palm` on the handle, on the wrist | DONE in code (v44), awaiting Tomas | a hand not on any wrist |
| 5.10 | 2 | Detective | R | brings the CASE CLOSED stamp down | ball + ellipse 1538 | stamp handle → `wrap_palm` | DONE in code (v44), awaiting Tomas | base + overlay rig |
| 5.10 | 1 | Detective | L | the coupe | ball + ellipse 1590 | stem → `wrap_palm` | DONE in code (v44), awaiting Tomas | |
| 6.1 | 1, 2 | Sofía | L, R | from behind: palms push the door shut; then at her sides | quiet, glove (push not logged) | push → `palm` ×2; then `quiet` | check | |
| 6.1 | 3, 4 | the Client in the photograph | – | in the framed photo | `client_ob` own hands | `quiet` | DONE in code (v44), awaiting Tomas | |
| 6.2 | 1 | Sofía (insert, bottom edge) | R | pulls the drawer out | fist on the drawer front | drawer handle → `handle_grip` (v5b) | FIX | a fist on a front reads "glued" |
| 6.2c | 1 | Sofía (insert, left edge) | R | finger along the bays | point, glove | in an insert → `point_t` | FIX | |
| 6.4 | 2, 3 | Sofía | L, R | sits on the desk, hands down | quiet, glove | `quiet` | OK | |
| 6.4 | 1 | Shadow at the door | – | silhouette | `client_ob` own hand | `quiet` | DONE in code (v44), awaiting Tomas | |
| 6.5 | 2 | Sofía | R | beckons with one finger beside her chin | beckon, glove (v44 change: relax/tuck swap) | no row; beckon was shipped | SHIPPED / NEW | D2 |
| 6.5 | 1 | Sofía | L | down, then held out | quiet → palm | `quiet` → `palm` | OK | |
| 6.6 | 3 | Sofía | R | hand left in the air | palm, glove | `palm` | OK | |
| 6.6 | 1 | Shadow | R | hand and watch come past her hand to the roll | ellipses | reaching → `palm` | DONE in code (v44), awaiting Tomas | |
| 6.6 | 2 | Shadow | – | rig's own hand | `client_ob` | quiet or none | DONE in code (v44), awaiting Tomas | second hand on one arm? B |
| 6.7 | 2 | Sofía (under the desk) | R | holds the roll to her chest | fist, glove | stick → `wrap_palm` | FIX | |
| 6.7 | – | Sofía | L | glove over her mouth | g_hide inline (not logged) | glove over her own mouth → `palm` (new row, 7 Dec) | FIX | C test 1A |
| 6.7 | 1 | Shadow | R | hand out over nothing | `client_ob` + ellipse 234 (2 layers) | `palm` | DONE in code (v44), awaiting Tomas | |
| 7.1 / 7.1c | 1 | Sofía | R | the roll held to her chest | fist, glove | `wrap_palm` | FIX | |
| 7.1 / 7.1r / 7.1c | – | Sofía | L | glove over her mouth, eyes over it | g_hide inline (not logged) | `palm` (new row, 7 Dec) | FIX | C test 1A |
| 7.1r | 1 | Sofía | R | the roll's hand at the bottom edge | fist, glove | `wrap_palm` | FIX | |
| 7.1 / 7.1c | 2 | Shadow (silhouette, behind) | – | hand | `client_ob` | `quiet` | DONE in code (v44), awaiting Tomas | |
| 7.2a / 7.2b | 1 | Shadow (shadow on the wall) | R | hand still out to the desk; then palm up, backing away | `client_ob` | `palm` | DONE in code (v44), awaiting Tomas | |
| 7.2a / 7.2b | 2 | Mom (shadow) | L | handbag | kit ball + `mom_on._hand` | bag handle → `handle_grip` | DONE in code (v44), awaiting Tomas | |
| 7.2a / 7.2b | 3 | Mom (shadow, right edge) | R | the other hand | kit ball + `mom_on._hand` | `quiet` | DONE in code (v44), awaiting Tomas | |
| 7.3 | 2 | Mom (shadow) | R | arm up, the bottle | kit ball + `mom_on._hand` | bottle → `wrap_palm` | DONE in code (v44), awaiting Tomas | |
| 7.3 | 3 | Mom | L | handbag | as above | `handle_grip` | DONE in code (v44), awaiting Tomas | |
| 7.3 | 1 | Shadow | R | hand out | `client_ob` | `palm` | DONE in code (v44), awaiting Tomas | |
| 8.1 | 2 | Mom | R | the smoking bottle, arm up | kit ball + `mom_bc._hand` + ellipse 380 (3 layers) | `wrap_palm` | DONE in code (v44), awaiting Tomas | |
| 8.1 | 3 | Mom (right edge) | L | handbag | kit ball + `mom_bc._hand` | `handle_grip` | DONE in code (v44), awaiting Tomas | |
| 8.1 | 1 | Client | R | hand by his belt, watch | `client_ob` | `quiet` | DONE in code (v44), awaiting Tomas | |
| 8.2 / 8.3 / 8.6 / 8.7 | 1, 2 | Sofía (awake) | L, R | blower held to her chest "exactly where the blueprint was", unrolls and toots (8.3, 8.6) | rig ball + ellipse + nail | a stick held to the chest in one hand → `wrap_palm`, diagonal, the other arm `quiet` (new row, 7 Dec) | DONE in code (v44), awaiting Tomas | D1: `on2_picture_pass` 0 faults on 8.2, 8.3, 8.6, 8.7 and her hands in 8.5; v43 md5 unchanged (140 frames); the blower turned mouthpiece-up (the C test had it rolled end up) so that it unrolls away from her face |
| 8.4 | 2 | Don | R | the coupe | acts ball + coupe ellipse 560 | stem → `wrap_palm` | DONE in code (v44), awaiting Tomas | |
| 8.4 | 4 | Don | L | fist, then thumbs-up | acts ball + fist ellipse 554, thumb ellipse 550 | `fist` → `thumb` | DONE in code (v44), awaiting Tomas | the thumb is not in the middle drawing |
| 8.4 | 1 | Client | – | the cork in his fingers | `client_ob` | `pinch` | DONE in code (v44), awaiting Tomas | |
| 8.5 | 1, 2 | Pam | L, R | sweeps with the broom, both hands on the handle | acts ball ×2 + broom ellipse 586 (off her wrist) | `wrap_palm` ×2 | DONE in code (v44), awaiting Tomas | the hanging arm could not take `wrap_palm` (wrist along the handle), so both hands go on the handle; wrists 18–43° off square |
| 8.5 | 3, 4 | Sofía | L, R | blower | as 8.2 | as 8.2 | FIX | |

**Count (table rows; one row can cover several hands or shots):**
- OK: 18.
- FIX: 54 (1 of them also NEW, 1 small).
- NEW: 2 (a glove over her mouth: 6.7 and 7.1–7.1c).
- SHIPPED / NEW: 1 (the beckon).
- Check: 2 (5.7, 6.1).
- EXEMPT: 1 (the robot).
- No hands: 2.

## Arms (not hands), to check in B

- `acts_ob.arm` (Don and Pam in 8.4 and 8.5) is one width. Fix it with the `rv_hands` TAPER / SHOULDER / ELBOW flags.
- The detective's arms are drawn twice in code, in the same place (`don_on._base` then the coat), so one arm shows per shoulder. Checked 7 Dec: not a visible fault. v44 places his hands at the coat arms' ends.

## The blower (8.2–8.7): reach, measured on 7 Dec

- On this rig the forearms come in level from the sides, and the blower is level.
- `wrap_palm`'s wrist is perpendicular to the stick, so with two hands on a level stick at the chest, the wrist does not meet the forearm.
- A hand at the lips is not possible either:
  - the target is 37 units from the shoulder, against bones of 48 + 48;
  - the elbow falls to the middle of the chest and the forearm hides under the dress.
- That attempt is removed.
- The script calls this the rhyme with 7.1, where the roll is held at her chest diagonally in one hand. A diagonal blower in one hand lets the forearm run into the wrist. To be tested as a still in D.

## Decisions for Tomas

- **D1:** Call `canon_hands.setup()` in v44? It switches every `palm` and `fist` to v6 and the wrist to tapered, the dream gloves included.
- **D2:** The 6.5 beckon: keep it as shipped (the canon allows it), or a new row through a silhouette test? The uncommitted v44 relax/tuck swap is also an old shape.
- **D3:** New rows to test as silhouettes (3 versions × 2 cold viewers each):
  - a glove over her own mouth (6.7, 7.1–7.1c);
  - the wrap held, seen from behind (3.4);
  - the blower as the 7.1 rhyme (diagonal, one hand);
  - the coin taken from the claw (4.2: `pinch` proposed).
- **D4:** Props over an eye in reaction shots:
  - the compact (2.3a, 2.3b);
  - the fan of notes (5.2, the hiding gag in the script).

  Exceptions, or move them?
- **Robot:** exempt (agreed before).

## Not logged by the code spy (seen in the frames)

These hands are missing from the inventory:
- the glove over the mouth (6.7, 7.1, 7.1r, 7.1c);
- the 5.7 glove;
- the bartender's second hand (5.3);
- Don's thumb (8.4, late drawings);
- the palms on the door (6.1);
- the gangsters' guns (1.2).

That is why step B is the picture check (`rv_layouts.picture_pass`, with a planted fault first), not the code spy.

## Uncommitted v44 changes made before this table (to recheck against it)

- 0:12 leg (`noir2_cast._gown_run_cycle`);
- 5.7 `palm` (`on2_motion_b5`);
- 6.5 swap (`on2_motion_b68`);
- `sofia_v4.NO_BALL` (flag, off, unused).

The 8.2–8.7 two-handed `wrap_palm` is still in the code under V44 and is FIX in this table (3 layers).

## Step D, the detective (7 Dec)

- **Front (`noir2_cast._detective44`, under V44):**
  - the glass in `wrap_palm`, its handle square to his forearm with the lens up (the lens's direction changes from v43 for that reason);
  - the wrap held in a `pinch`;
  - the stamped page: its top edge in two `clutch`es (the hands at its corners), then held up by its bottom edge in a `pinch`, the words clear;
  - a `fist` on his hip;
  - the coupe in 5.10 by its stem in `wrap_palm`;
  - otherwise `quiet`.
- **From behind (`detective_back`):**
  - the hanging hands `quiet`;
  - the wrap's hand a `fist` (row of 7 Dec);
  - the stamp's hand a `fist` drawn after the stamp, and the stamp drawn where the hand is.
- **Kept for Tomas to decide:** the glass inserts (3.3, 5.9's big glass, 5.2 from the bottom edge) keep the canon `fist` (v6 after `setup()`). There the handle runs along the forearm, so `wrap_palm` would put the wrist square to an arm that does not come from that side. Moving to `wrap_palm` means re-staging the forearm from the side.
- **Checks:**
  - `on2_picture_pass` with V44: 0 faults on every drawing of 3.2, 3.3, 3.4, 5.9 and 5.10;
  - v43 md5 unchanged (140 frames).

## Step D, Mom (7 Dec)

- **`noir2_cast._mom_up44` (V44), used by the shadow on the wall (7.2a–7.3) and in colour (8.1):**
  - Mom's own `_hand` and kit's ball are gone; one hand at each arm's end.
  - The bottle: the bottle first, then the canon `fist` over its body. The bottle continues her arm, so `wrap_palm`'s square wrist cannot meet it, the same case as the glass inserts.
  - The handbag hangs from `handle_grip` v5b round the top of its handle.
- **Checks:**
  - `on2_picture_pass`: 8.1 has no fault of hers (8.1's remaining faults are the Client's).
  - 7.2a–7.3 are black silhouettes, which the check cannot read. They were looked at by eye: the silhouette is unchanged.
  - v43 md5 unchanged.
- **Open:** whether the glass inserts and the bottle keep `fist` (held along the forearm), or get re-staged for `wrap_palm`. Tomas has not said.

## Step D, the Client, the Shadow, the rich hands and Don at the party (7 Dec)

- **`client_ob.CANON_HANDS`** (opt-in, set by `on2_motion.frame` under V44): the Client's rig hand, its oil creases and its inline open hand are not drawn. Every hand at his arm's end is `hands_ps` (`quiet` by default). This covers him in colour (8.1, 8.4), as the Shadow's black figure (2.4, 6.x, 7.x), the gangsters (1.2), the guests (5.1) and the photo (6.1).
- **The Shadow's lit hand** (`noir2_cast.shadow`, `on2_board.arm_in`): row `palm`, the watch on its wrist; the rig draws no hand on that side.
- **The rich hands** (5.1, 5.2): the notes by their edge in a `clutch` turned to the forearm; the coupe by its stem in `wrap_palm`.
- **8.4:**
  - the Client's cork in a `pinch`;
  - Don's thumbs-up (row `thumb`, a `fist` before it comes up);
  - his coupe by its stem in `wrap_palm`;
  - no ball, no ellipse hand.
- **Found and fixed on the way:** `hands_ps.draw` needs a unit forearm direction (`thumb` and `two_s` step along it). `noir2_cast._bare_hand` now normalises it; before that, Don's thumb was drawn off screen.
- **The check:**
  - the code spy no longer logs the Client's rig hands when `CANON_HANDS` is on (they go through `hands_ps` and are logged there);
  - its LAYER plant is now the rig's ball forced back under Sofía's `wrap_palm` (8.3), because the first v44 8.3 is gone;
  - `selftest` exit 0;
  - with V44: 0 faults on 1.2, 2.4, 5.1, 5.2, 5.4, 6.1, 6.4, 6.6, 7.2a, 8.1 and 8.4;
  - 6.7 and 7.1–7.1c still fail on the glove over her mouth (row `palm`, next);
  - silhouettes are not seen by the check (7.2–7.3).
- **v43 md5:** unchanged (140 frames).

## Step D, Sofía in the dream (7 Dec, approved by Tomas)

- **Rows used:**
  - `g_hide` (6.7, 7.1–7.1c): glove over her mouth is row `palm` (C test 1A), d=(-0.48,-0.88), two-bone elbow low and out; the roll in the other hand is `wrap_palm` square to the roll's axis;
  - the compact (2.2, 2.3a) and the notes are `clutch`, turned to the forearm, knuckles in `GOWN_SHADE` (`of_cast.KNUCKLE`);
  - the coin (4.1a, 4.2) and the lipstick (5.6) are `pinch`;
  - the pointing hand on the map (5.5, 6.2c) is `point_t`;
  - the drawer (6.2): `palm` reach, then `handle_grip_v5b` on the handle.
- **The check:** full-film `on2_picture_pass` with V44 gives 0 faults after the code spy stopped logging the v43 inline `g_hide` under V44; `selftest` exit 0. Silhouettes and hands under 40 px are not seen.
- **v43 md5:** unchanged (140 frames); `client_ob`, `of_cast.clutch` and `sofia_v4` drawn alone also match HEAD.
- **2.2 (Tomas 7 Dec: clutch from the side):** the forearm now comes in from the right edge; the clutch is on the base's right rim, four fingers over its front, the thumb showing above them.

## Step D, the bartender (7 Dec, approved by Tomas)

- **Tomas's picks (7 Dec):**
  - the pour is a `fist` round the bottle, because the bottle runs 24° off his forearm and `wrap_palm` cannot be drawn there. This also closes the along-the-forearm question: the inserts 3.3, 5.2 and 5.9's big glass, and Mom's bottle, stay `fist`;
  - polishing is the glass in a `clutch` at its side, with the cloth on a `fist` going round the rim;
  - the square patches on his shoulders get fixed with this step.
- **Code:**
  - `noir2_cast._bartender44` under V44: no rig ball (`no_hands`), one canon hand at each arm's end;
  - the glass hand moved in from the frame's edge to (10, 86), so the glass is whole in 5.3, 5.9 and 5.10;
  - the cloth hangs from a `fist` when it is not polishing.
- **Shoulders:** `cand_bc.SHOULDER_UNDER` (opt-in) draws the joint between shoulder and chest behind the arm, then the shoulder cap over the arm's root without an inner line. The square patch was on the bartender only in this film; the Client's rig has the same patch, but his jacket shoulders hide it in every v44 frame looked at (8.1, 8.4, 5.1, 1.2).
- **The check:**
  - `on2_picture_pass` with V44 gives 0 faults on 2.2, 5.3, 5.9 and 5.10 (99 drawings);
  - `selftest` exit 0;
  - v43 md5 unchanged (140 frames), and every `cand_bc.macho` pose matches HEAD.
- **New rows on the canon page:** "bottle along the forearm → fist" and "polishing a glass → clutch + fist", chosen by Tomas; cold test at step E.

## Step D, 5.7 and 6.1 (7 Dec, approved by Tomas: "gerai padaryta")

- **5.7, row `palm` (Tomas: flat on the near corner):**
  - her glove is flat on the card's near right corner while it slides away (d 0–5), then lifts off at once to the bar left of her hair, then leaves;
  - `on2_hands.over_shoulder(low=150)` (opt-in) puts her shoulder lower, so her hair no longer covers 555 0142;
  - Tomas, 7 Dec: "from behind, at the number, the hand climbed onto her head". `over_shoulder(hand_behind=True)` (opt-in) now draws the hand before her hair, so her near hair covers her own hand. At d 0–2 the hand is mostly hidden; from d 4 the fingers show on the card's corner.
- **6.1 (Tomas: one hand; then "the hand hangs on her head"):**
  - `noir2_cast.star_back(push=(None, (72, -260)))` (opt-in): her right arm is raised by two bones, with row `palm` on the shutting leaf beside her hair (not above it), and her left arm hangs in row `quiet`;
  - the door is as wide as she is, so for the push (d 0–3) she stands 30 px left (x 140), leaving the leaf free beside her hair. At d 4 she turns to us at x 170, as in v43; the turn hides the step.
- **Seen at 270 px, open:**
  - 5.7 at d 5: her fingertips touch the edge of the final 2 (still readable);
  - 5.7 at d 0–1: the hand is behind her hair, and only the arm shows at the edge.
- **The check:**
  - `on2_picture_pass` with V44 gives 0 faults on 5.7 and 6.1 (40 drawings);
  - `selftest` exit 0;
  - v43 md5 unchanged (140 frames).

## Step E paused (Tomas 7 Dec: "no render; the bartender's hands are not fixed; frame by frame, every hand, from the code")

### The bartender, every drawing (code: `noir2_cast._bartender44`; act from `on2_motion_b5.m5_3`)

| Shot, drawings | His right hand (screen right) | His left hand (screen left) | Verdict |
|---|---|---|---|
| 5.3 d0–10 (polish) | `clutch_to` on the glass's side, (406, 390), at its wrist | `fist` on the rim, (377–395, 336–345), at its wrist; cloth `_bt_cloth(hang=False)` | **A:** the cloth (0.94 grey) disappears on the white jacket, so it reads as a fist on the glass, not polishing |
| 5.3 d10→11 | still | jumps 150 px, from the rim to hanging at (227, 462), in one drawing | **B:** a hand jump (act polish → None) |
| 5.3 d11–14 | glass still in the clutch | hanging behind Sofía's head (hidden) | OK |
| 5.3 d14 | | | **D (a prop, not a hand):** the coupe appears on the bar with no hand (as in v43) |
| 5.3 d14→15 | the glass vanishes and the bottle appears in the fist; the hand moves 47 px | hidden | **C:** a hand jump, and the glass leaves with no hand putting it down |
| 5.3 d15–27 (pour) | `fist` on the bottle, (446, 430), 11 px from the wrist, the bottle along the forearm (row approved) | hidden | OK |
| 5.3 d27→28 | the bottle vanishes and the glass is back in the clutch | hidden | **E:** a hand jump |
| 5.9 d0–26 | glass in a `clutch`, (504, 400) | `fist`, (412, 437), behind the detective's glass | OK, still |
| 5.10 d1–29 | glass in a `clutch`, (453, 430) | `fist`, (303, 491), behind the detective | OK, still |

His arms reach no lower than about y 464 (two bones, 108 units × 1.55), so his hands cannot reach the bar top (y 640). The glass and the bottle can go out of the frame only to the right (his shoulder is at x 526).

### The bartender, fixed (Tomas 7 Dec: the hands move between the jobs; a striped towel)

| Drawings | His right hand | His left hand |
|---|---|---|
| 5.3 d0–10 | the glass in a `clutch` (406, 390) | `fist` on the rim with a striped mid-grey towel; it now reads on the white jacket |
| 5.3 d11–12 | carries the glass out past the right edge (514, 351) → (622, 312) | comes down over three drawings (321, 387) → (264, 432) → (227, 462); the towel hangs from it from d12 |
| 5.3 d13–14 | comes back with the bottle in a `fist`: (541, 362) at the edge, then (460, 412) tipped 1.2 | hanging, behind Sofía's head |
| 5.3 d15–27 | the pour, as approved | hanging |
| 5.3 d28–29 | carries the bottle back out to the right: (530, 374), then off the frame | hanging |

- **Code:** `noir2_cast._bartender44` acts `("swap", u)` and `("back", u)`; `on2_motion_b5.m5_3` under V44 (d11–14, d28–29). Every target is inside two bones.
- **Left as v43:** the coupe still appears on the bar at d14 with no hand, because his hands cannot reach the bar.
- **The check:**
  - `on2_picture_pass` with V44 gives 0 faults on 5.3, 5.9 and 5.10 (87 drawings);
  - `selftest` exit 0;
  - v43 md5 unchanged (140 frames).

### The bartender rebuilt (Tomas 7 Dec: "cardboard arms"; five poses approved)

- **The arm:** `noir2_cast._arm44` (opt-in through `_macho44_ref`, a copy of `cand_bc.macho`'s source; `cand_bc` itself is unchanged, and every `cand_bc.macho` pose is md5-identical to HEAD).
  - The bones are fixed: 86.8 / 80.6 px, width 48.1 px in every pose.
  - The upper arm narrows to a round elbow, the forearm tapers to a wrist about 0.6 of the elbow, and a bent elbow gets a crease.
- **Hands:** one size (24). Polishing: the towel under a flat `palm` on the rim. The glass: `clutch`. The bottle held up: `wrap_palm`.
- **The pour:** his elbow out and bent about 60° (interior angle 118°). The hand grips the bottle from above along the forearm (`_bt_bottle_along`), the four fingers across its body.
- **The stream:** `pour_stream`, a parabola under gravity that thins as it falls and ends on the coupe's rim. The coupe is set where the stream lands (`bt_pour_land`).
- **Drawings in 5.3:**
  - d0–10: polish;
  - d11–14: the glass out to the right, the towel hand down, the bottle in from the right and held up;
  - d15: the bottle turning (`tilt`);
  - d16–27: the pour;
  - d28: turning back;
  - d29: going out to the right.
- **The check:**
  - `on2_picture_pass` with V44 gives 0 faults on 5.3, 5.9 and 5.10;
  - `selftest` exit 0;
  - v43 md5 unchanged (140 frames);
  - `cast_on3` (which patches `cand_bc.macho`'s source) still imports.
- **Open:** the coupe still appears on the bar at d14 with no hand (his hands cannot reach the bar).

## One arm for everyone (8 Dec, approved by Tomas: "viskas, tvirtinam")

- **`noir2_cast._limb44` is the one arm drawer of v44:** the upper arm grows out of the body, the forearm is drawn over it, and the hand sits at the forearm's end. It is used by:
  - the bartender (`_arm44`);
  - Pam, Don and Mom (`_kit_arm44` through `kit.ARM_FN`, opt-in);
  - the Client and the Shadow figure (`client_ob.LIMB44`, opt-in);
  - the Shadow's lit arm (`on2_board._arm_in44`);
  - Don's arm from behind (`detective_back`).
- **Don:**
  - his shoulder joint is at the coat's shoulder (50, was 40);
  - each elbow is re-solved to hang down (`_elbow_down`), keeping the same hands;
  - the CASE CLOSED page is held at his belly.
- **The measurement** (`/tmp/hj/limbcheck.py`, on every drawing, 1610 arms): the hand 0–3 px from the forearm's end, the wrist within 12° of the forearm, the elbow under 140°, and a hand below the shoulder never with the elbow out (at least 45° under the shoulder's level, no further out than half the upper arm).
- **Named exceptions:**
  - Don's stamp from behind at the chest-high bar (5.10 d6–d8);
  - the bartender's polish (5.3 d0, d7: the elbow inward, in front of his chest);
  - the black silhouettes (1.2 gangsters, 6.7 and 7.2a the Shadow figure).
- **Fixed on the way:**
  - the bartender's bottle turn (wrist 51° off) and carrying out at mid height;
  - Don's stamp in his fist at the forearm's end, the page clutches turned to his forearms;
  - the Shadow's lit hand in 6.7;
  - the Client's cork hand in 8.4 turned to his real elbow;
  - Mom's bag arm hanging;
  - Pam's sweep with her elbows down.
- **The check:** `on2_picture_pass` 0 faults on every changed shot; `selftest` 0; v43 md5 unchanged (140 frames); `cand_bc`, `client_ob`, `of_cast` and `sofia_v4` drawn alone match HEAD; `cast_on3` imports.

## Sofía, the one arm check (8 Dec, approved by Tomas)

- In the dream every arm is registered (`_glove_arm`), with her elbows re-solved to hang (`_elbow_down`, the outer elbow when the two are about level). `GLOVE_KEEP` keeps the rig's own elbow for the beckon (D2) and for the hand at her mouth (test 1A).
- **Poses under V44 (`POSES44`):**
  - the run's fists swing at her hips;
  - in the offer her hand is held out with the forearm level.
- **Hands at the forearm's end, turned to it:**
  - the compact and the notes (`clutch`, via `_sof_arm`);
  - the roll (`wrap_palm`, square to her forearm);
  - the palm at her mouth.
- **Kept, approved:**
  - the compact close to her shoulder (2.3a/b, bend 166°);
  - the run's elbows a little out (2.6, 3.1, 0.53–0.66 of the upper arm).
- **Awake Sofía:** passes the check unchanged.
- **Tomas, 8 Dec, after the three-row comparison:**
  - the run (2.6, 3.1) and the offer to the Shadow (6.5–6.7) go back to v43: `POSES44` is empty, and `GLOVE_KEEP` covers these poses;
  - 4.2: her hand comes in over two drawings (d4, d5);
  - 4.1a was already in over three drawings, and stays.

## Step E2 (8 Dec): the cold viewers' three arms, fixed (Tomas: "ok", then "tvirtinu" on on2_e17_three_arms.png)

Both cold viewers of the v44 540 render (sheets at 2 fps) flagged the same arms, none of them touched before:

| Shot | Viewers | Fix |
|---|---|---|
| 6.2 drawer | "a straight red plank with a fist" | `DRAWER44`: the camera over her shoulder (`on2_hands.over_shoulder`, side -1, as 5.4/5.7): hair and shoulder near, elbow in frame, palm on the reach, fist on the handle |
| 8.2-8.7 awake Sofía | "the forearm a plank from the bottom edge" | `noir2_cast._party_arm44` swapped in for `sofia_v4._arm` in `party()` under V44: red sleeve to the elbow, bare tapered forearm, through `_limb44` ("Sofia awake"), elbow down; the blower's hand at the registered wrist |
| 8.4 Don | "the elbow out like a wing; the arm jumps" | `acts_ob.arms()` (bypassed `kit.ARM_FN`) replaced by `_kit_arm44` (Don's shoulder 50, elbow down). Thumb: target (86, sy+4), elbow under the shoulder, forearm up; d11 an in-between, forearm level, fist. The coupe arm (measured now for the first time: drop 41°, wrist 23°): hand (0, sy+56), forearm level across his chest |

Checks: limbcheck 6.2 + 8.1-8.7 404 arms, 0 flagged; picture pass 168 drawings, 0 faults; selftest exit 0; v43 md5 140/140 identical.
Left on purpose: 5.1/5.2 insert fists from the edge (canon "hand + stub from the nearest edge"), 7.3 silhouette arm.

## Step E3 (8 Dec): cold viewers on the E2 render, and v44 frozen (Tomas: "A")

Two fresh viewers on the 540 render (2 fps sheets, 180 px tiles) told the story right, but still flagged arms across the film, the three fixed ones included:
6.2 (98–99) "a long straight red pole" at sheet size (the hair does not read as a person, the elbow barely bends);
8.2 (139–141) awake Sofía's elbow "out like a wing" (the limb check allows 0.5 of the upper arm out; the eye does not);
8.4 (147) the thumb "pops in" (the d11 in-between is 1/12 s, under the 2 fps sampling).
They also flagged approved choices (the pour, 5.7, the run and the offer in v43, Pam's broom, the inserts).
By rule 7 (two runs, faults not going down) I stopped and asked. Tomas picked A: v44 frozen as it is, 1080 master and README.
Left for a later round, not done: the elbow-out limit 0.5 -> 0.25, a cold test on larger hand crops instead of 180 px sheets.

Master: `on2_film_v44_1080.mp4`, 1080×1920, 30 fps, BT.709, 2385 frames, −15.0 LUFS, −2.2 dB peak, sound md5 equal to v43,
first and last frame equal (mean difference 0.25), against the 540: PSNR average 36.3, lowest 28.8 in 1.2 (rain), no shot dips.
