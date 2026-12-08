# The Onboarding: the hand jobs, v1 (canon §0 step 0)

7 Dec. This plan lists every hand of the film as built (52 shots, `ob_anim.py`): its job and the row of the canon table. The canon is DITreneris/uptimez `docs/rules-hands-and-phones.md`, read whole at `a5ca3a9`, plus `docs/rules-legs.md`. It is written before any hand is drawn again. Nothing here is drawn yet. The working copy's canon pass from 7 Dec is not committed and is redone from this table. Where it broke a rule, the table says so.

L/R means the screen side. "Row" is the canon's function. **NEW** marks a job with no row: it stops until three silhouettes at 270 px and two cold viewers pass, then the row goes into the canon (§0.2).

## A. Wiring (once, before any shot)

1. **`canon_hands.setup()`**: hands_lr, the v4 sheet with phone v4c, `relax`→`quiet`, v6 `palm`/`fist`/`clutch`/`wrap_palm`, tapered wrist and pinch v9.1. Every frame runs in `with canon_hands.shot(label, jobs=n)` and calls `canon_hands.frame(cut=...)`.
2. **One hand for the cast** (`kit.HAND` = `hands_ps.hand` through `canon_hands.people()`). Don and Pam use `acts_ob.arm` and `kit.arm`.
   - **The Client** (`client_ob` with `cand_bc.limb`) is routed from the episode, as in episode 16 (`rv_hands.CLIENT_CANON`): rows by shot, default `quiet`. No `offer` palm of its own, no oil creases.
   - **Sofía** (`sofia_v4._arm`, her own ball and nail dot) is routed the same way.
3. **The arm** (canon "The arm", from `rv_hands`, opt-in):
   - **TAPER**: w+3 at the shoulder, w+1 at the elbow, w−4 at the wrist, one cut-out.
   - **SHOULDER**: a raised arm pivots at the torso's top corner.
   - **ELBOW**: a crease at the inside corner of a bend over 15°.
   - Who gets it:
     - Don and Pam: `acts_ob.arm` = `rv_hands.arm_tapered`.
     - **The Client's `limb`** and **Sofía's `_arm`** draw their own arms. They get the same widths and crease through an opt-in in the episode. This is the Client's elbow (5.4, 10.3, 3.12, 4.2): today a square block.
   - Rule: an elbow under 20° that does not hang is a pole, and over 140° is a lump. Each pose is checked against that.
4. **One hand per wrist.** A prop sits at the hand the pose returns ("one hand, two passes": the prop in the hand's coordinates, then the same hand on top). No ball, finger stroke or `hands_ob` shape over a rig's hand.
   - `hands_ob` (`point`, `palm`, `edge`, `pinch`, `hold_pearl`) and `sofia_ob._fingers` go.
   - Pam's rig draws its arms twice (`pam_mf`: `kit.person`, then over the cardigan). The first pass ends with no hand.
5. **Inserts at the frame's edge**: a hand and a short wrist stub, `of_scenes.insert_cuff` (not hand-drawn cuts). An insert in the middle needs the owner in the shot.

## B. The jobs, shot by shot

| Shot | Who | Hand | Job | Row | Notes |
|---|---|---|---|---|---|
| 1.1 | Client | L, R | walks in, hanging | `quiet` ×2 | |
| 1.1 | Don, Sofía, Pam | all | standing | `quiet`; Sofía L clipboard, Pam L tablet (below) | wide shot |
| 1.1, 1.2 | Pam | L | the tablet | `phone_grip` v4c | Tomas: the tablet = the phone row |
| 1.1, 1.2 | Pam | R | typing on it | `point_t` | |
| 1.1, 1.2, 3.1, 4.1, 5.6, 6.6, 6.7, 8.2, 8.4 | Sofía | L | the clipboard | **change**: tucked under her arm (as her "show"), hand `quiet` | canon "Holding": a sheet below a top-edge `clutch` reads as glued. Today's `clutch` breaks it |
| 1.3 | Client | L, R | frame round his neck, hands down | `quiet` ×2 | v12's gag, frozen |
| 1.4, 3.9 | Don | L, R | tugs his vest edges, proud | **NEW** (upright edge). Recommended: **`quiet` ×2 at his sides**, as 4.1/5.1 (Tomas 7 Dec) | three tries spent: v19 fists, v20 tug, 7 Dec turned clutch |
| 1.5a | Pam | L, R | takes the frame off him by its sides | `board_two` (clutch at the upper corners) | the frame narrower than her forearms are apart |
| 1.5b | Pam | L, R | after the cut, coming down, hanging | `quiet` ×2 | |
| 2.1 | Don | L | hand out to shake | `palm` | |
| 2.1 | Client | R | his hand coming to meet it | `palm` | the gap kept (two hands near read as a handshake: that is meant here) |
| 2.2 | Don, Client | out | robot between, frozen | `palm` (held) | robot paddle: not a human hand |
| 2.3 | Don | L | stranded, hand out | `palm` | |
| 2.4 | Client | R | lowers his hand | `palm`→`quiet` | |
| 3.1 | Client | L, R | shows the plan MY GARAGES | `board_two` | check: board narrower than forearms apart, wrists show |
| 3.2, 3.3, 3.4, 3.6 | Sofía, Client | all | talk / close-ups | `quiet` where seen | 3.4/3.6 no hands in frame |
| 3.7 | Sofía | R (insert from below) | comes up and takes one pearl | `pinch` v9.1: `reach`→`grip` | insert_cuff stub + bracelet; then her face |
| 3.7, 3.8, 3.9 | Sofía | R | turns the pearl | `pinch` `grip`/`hold` | pearl first, pads over it |
| 3.12 | Client | R | holds the roll | `wrap_palm` (back, roll, front) | |
| 4.1 | Don, Client, Sofía | all | Don sells, hands down | `quiet`; Sofía L clipboard as above | |
| 4.2 | Client | R | holds the roll back | `wrap_palm` | |
| 4.2 | Don | L | open palm | `palm` | |
| 4.3 | Client→Don | R / L | handover: his fingers let go late | Client `wrap_palm`→`palm`; Don `palm`→`wrap_palm` | canon: handover close, both hands in frame, ≥1.0 s; reach `palm`, then in the hand |
| 4.4 | Don | L | sets the roll down without looking | `wrap_palm`, then `palm` (let go) | |
| 4.5 | (Don) | | roll in the slot | no hand | v19 has none |
| 4.6, 6.9 | Pam | L, R | still / "empty hands" | 4.6 `quiet` ×2; **6.9 `palm` ×2** | 6.9's job is the empty hands |
| 5.1 | Pam | L / R | tablet / one finger up | `phone_grip` / `point` (in front of the chest) | not at the ear (phone-call rule) |
| 5.1 | Don | L, R | glowing, at his sides | `quiet` ×2 | |
| 5.4, 10.3 | Client | R | checks the watch | `quiet`, **arm by ELBOW/TAPER** | the elbow fault |
| 5.5 | Don | | "Approved." | `quiet` | |
| 6.1 | Sofía | R / L | takes Pam's tablet without a look | `palm` reach → `phone_grip`; clipboard under the other arm | Pam: `phone_grip` → `palm` (let go); handover ≥1.0 s, both in frame |
| 6.2 | Sofía | L | holds the tablet to him | `phone_grip` | one hand, no hand under it |
| 6.3 | Sofía | insert, from below | holds the tablet | `phone_grip` + `insert_cuff` | today's `clutch` is wrong |
| 6.3, 6.4 | Client | insert | presses with his thumb, a print in oil | **NEW** (thumb press). Nearest: `tap_insert` (`point_t`) | silhouette test: thumb press vs tap |
| 6.5 | Client | | "That worked." | `quiet` | |
| 6.7, 6.8 | Sofía | insert | her CV into the welcome pack | `pinch` on the sheet's corner (+ insert_cuff) | a top-edge clutch reads as glued; a pinch on a corner read 2/2 |
| 6.8 | Client | insert from the left | takes the pack | `palm` reach → `wrap_palm` | sleeve to the edge, insert_cuff |
| 7.1 | Don | L | pushes the terminal between them | `palm` (contact all the way) | |
| 7.1 | Client | R | taps his card | `pinch` (card by its corner) | |
| 7.3 | robot | | leans to the card | robot | |
| 7.4 | Don | R | looks at his unshaken hand, pumps it | `fist` | v19 ball |
| 8.1 | robot | | tips the bin | robot | |
| 8.3, 8.4, 9.1, 10.4, 10.5 | Don | R raised | a hand up for someone to take | `palm` (raised, open) | elbow bent ≥20° (pole rule) |
| 8.5, 9.1, 10.4, 10.5 | Pam | L | picks one strip | `palm` reach → `pinch` on its end | the strip runs away from the pads |
| 8.5, 9.1, 10.4, 10.5 | Pam | R | the strips she has | `wrap_palm` round the bundle | |
| 8.5, 9.1, 10.4, 10.5 | Pam | legs | **kneels** | **NEW legs row** (rules-legs: no kneel row) | audit P0-7: v19 "cut in half". Stop. Opt-in function, silhouettes, 2 cold viewers, row into `rules-legs.md` first |
| 9.1 | Sofía | L | tablet / phone | `phone_grip` | |
| 10.1 | Client | R | a strip settles in his palm | `palm` | |
| 10.2 | Client | insert | strip on his palm, a bay and a 7 | `palm` + `insert_cuff` | today's hand-cut cuff goes |
| 10.3 | Client | R | into his pocket | **NEW** (hand in pocket). Or simplify: the hand leaves the frame | |
| 10.5 | Client | R | takes the strip out, looks | `pinch` | |
| 10.4, 10.5 | portrait | | the Client in the frame on the wall | `quiet` | a photo, not a person in the scene |

## B2. The table checked against every drawing (7 Dec, 922 drawings)

Every hand drawn was logged: who, function, row, screen side, place. `hands_lr.check` ran per person. Then three drawings per shot were looked at with each hand cropped and named (`/home/claude/review/handcheck/hc_00..15.png`). Found and already fixed in the working copy:

1. **Left and right: 651 faults → 23.** `ob_hands.hand` passed kit's elbow-bend sign as `arm` (the canon names this fault: `of_cast.quiet_hand`). It now passes the screen side.
   - Its side is kept through the shot per person and arm, not per drawing order. In 1.1 the Client walking in shifted every index.
   - Two drawings of one person in a frame (the Client and his portrait, 10.4–10.5) get two keys.
2. **Two hands on one wrist:**
   - **3.1, the Client**: kit's ball under each `clutch`, in all 39 drawings. This was in the v21 release too, and `qa_ob_hands` passed it.
   - **1.5a, Pam**: the rig's hands under `pam_arms`' hands.
   - Both now end in "none". In every drawing, every wrist now has one hand.
3. **The robot** got canon human hands from `kit.HAND`. Its grippers are back as v19.

Still faults (go into the work, E5):
- **1.5b Pam, 9 drawings: thumb turned away from her body.** Her arms come down from the hang through level, and the kept side holds the raised one. Canon: the side changes only when a forearm crosses level. Re-key a hand when its forearm crosses level.
- **10.5 Client, last 5 drawings: two left hands.**
- **Hands of two people touching:**
  - 4.1: Client R and Don L at their sides (two hands near read as a handshake);
  - 8.2, 8.4: Pam and Sofía.
  - Fix: keep a measured gap (step 3).
- **Badges covered by a hand (`qa_ob`):**
  - SOFÍA in 3.7–3.9, by the pearl `pinch` (the pearl moves along the strand away from the badge);
  - PAM in 5.1, by the `phone_grip`;
  - PAM in 8.5, by the `wrap_palm` bundle.
- **Hidden hands still drawn:** the portrait's hands behind the plaque (10.4, 10.5) → "none".
- **Hands that no canon function draws, so the log does not see them:**
  - `ob_chain.his_thumb` (6.3, 6.4: row C2);
  - the Client's pocket cover (10.3: C3);
  - `hands_ob.palm` in 10.2 when the flag is off.
  - Only the picture pass (D) sees these. It is the gate that must come first.
- **Rows the table names that are not drawn yet** (the drawings still show `quiet`):
  - Don's raised hand (8.3, 8.4, 9.1, 10.4, 10.5) is a raised `quiet`. It looks like a fist. Table: `palm`.
  - 7.4 `fist`, 6.9 `palm` ×2, 7.1 the card `pinch`.
  - Sofía's clipboard `clutch` (glued) and the 6.3, 6.8 insert `clutch`es: the table changes them.

## C. New rows (they stop the shots named until they pass)

1. **Don's vest tug (1.4, 3.9).** Recommended: change the gesture to `quiet` ×2. The same job failed three times.
2. **Thumb press with a print (6.3, 6.4).** Three silhouettes: thumb press, `tap_insert`, a flat finger.
3. **Hand in the pocket (10.3).** Or drop it: the hand goes out of frame.
4. **Pam kneels (legs).** Three silhouettes:
   - (a) both knees down, shins back along the floor and seen;
   - (b) one knee down, the other foot flat;
   - (c) the legs hidden by the heap of strips.
   - Then two cold viewers and the row into `rules-legs.md`.

## D. Gates (before Tomas sees a still)

- **`canon_hands.shot(label, jobs=n)`** per shot, with this table's count per shot. It fails a hand not on the list (step 0) and a thumb on the wrong side (`hands_lr.check`).
- **The picture pass** (`rv_layouts.picture_pass` adapted): every skin-coloured hand-sized shape that touches no canon hand fails. Its plant: v19's rig hands must fail.
- **`rv_hands.gesture_faults`**: a point level, a raised point's aim and gap, no fists on the hip. Run on every drawing.
- **`qa_ob_hands.py`**: one hand per wrist, the forearm shows. Plant: v19 1.5.
- **`qa_ob.py`**: badges whole or unseen. Today's pass covers PAM in 5.1 and 8.5 and SOFÍA in 3.7–3.9. Every new hand runs it.

## E. Order of work (PNG only, no render until Tomas says)

1. Tomas approves this table and picks for C1 and C3.
2. Wiring A1–A5, opt-in. The v19 pin stays md5 `e1ce33ac…`.
3. The film's **hand sheet**: every row above at the film's scale, L and R, male and female, full size and at 270 px.
4. Silhouette tests C2 and C4, two cold viewers each. The rows go into the canon.
5. Shot by shot, in the order above: one still per shot at full size and at 270 px, side by side with v19. Gates D on every drawing.
6. Tomas looks at the stills.
7. A 10 fps strip of each changed shot, then a cold test of the whole film (3 viewers).
8. Only then: render, Whisper, loudness, release docs.

## F. Drawn (7 Dec, after "daryk"; working copy, not committed, no render)

Picks I made where Tomas did not answer, each the plan's recommendation:
- **C1:** Don `quiet` ×2 in 1.4 and 3.9. Acts `pro` and `tug*` use the `stand` arms.
- **C3:** the hand in the pocket draws nothing, so no hand shows.

Rows that differ from table B, and why:
- **1.5a:** `board_two` (clutch at the upper corners) put her right arm across her face, against "a face beats a gesture". It is drawn with the frame row (uptimez PR #24): palms ×2 under the plate's bottom edge, the fingertips under it. The frame's top stays under his chin.
- **6.3, 6.4:** C2 (thumb press) failed its silhouette test: 0/2 clear, the v19 thumb read as "a club", 2/2. It uses the existing row `tap_insert` from the left edge in his green sleeve, so no new gesture is needed. The print is his fingertip's.
- **6.3:** Sofía holds the insert tablet in `phone_grip` v4c from below: the forearm to the edge, the thumb on the left bezel, the fingers on the right.
- **6.8:** the pack is held by `clutch` on its edge.
- **Sofía's clipboard:** tucked under her screen-left arm (as her "show" does), with the hand on its lower edge at her hip, inside her outline.

Pam kneels (C4), a new legs job, so the test comes first:
- Round 1 split: the shins back read as "sitting"; the heap read as "sunk / a skirt".
- Round 2, `KNEEL = "one"`: **2/2 "kneeling on one knee"**. The near knee is down with its shin back and the shoe on its toe; the far foot is flat with its knee up.
- Drawn in 8.5–10.5 with legs as wide as her standing ones.
- **Row proposed for `rules-legs.md`** (not pushed; Tomas decides): *A person kneeling to pick things off the floor: one knee down, its shin back along the floor and the shoe on its toe; the other foot flat in front, its knee up; the torso upright.* (`acts_ob.KNEEL = "one"`)

Arms: `rv_hands.arm_tapered` (TAPER, SHOULDER, ELBOW) for Don and Pam. The Client and Sofía get the same tapered arm (`ob_hands.tapered`), with a round elbow and a crease at a bend over 15°.

Wiring:
- `client_ob.py` is read as text by `client_of`, so it is not edited. The episode patches it from `ob_hands.client_canon`: the rows, the "offer" pose passed as its angles, and its oil creases dropped.
- `of_scenes` sets `kit.HAND` to of_cast's cartoon hand when imported. `ob_hands.setup()` imports it first.

Gates, all on all 922 drawings:
- `qa_ob` clean.
- `qa_ob_hands` 0 faults; its plant passes.
- **`qa_ob_picture.py` (new): 0 faults.** Its plant, v19, has 498.
- The side audit (`hands_lr.check` per person): 0. The one exception is a thumb that changes side where its forearm crosses level, which the canon allows and the audit marks.
- One hand per wrist: every wrist.
- The v19 pin: 922 drawings, 0 changed.

Hands of two people within reach of each other:
- The handshake, 2.1 and 2.2 (meant).
- The handover, 4.3 (meant).
- Sofía passing Pam and Don as she walks him to the door: 8.4, 4 drawings; 8.2, 1 drawing.
