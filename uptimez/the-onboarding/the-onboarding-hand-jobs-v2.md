# The Onboarding v22: the hand jobs, v2 (canon §0 step 0)

8 Dec. Every hand of the v22 cut (60.75 s, 40 shots) as it is drawn today: its job, the canon's row, and what still has to be done. v1 (7 Dec) listed v21's 52 shots; this page replaces it for v22. The canon is DITreneris/uptimez `docs/rules-hands-and-phones.md` with the two insert rows of 8 Dec (`tap_insert` v10, `phone_grip` v5).

**How it was made.** The "rows drawn" column is not typed from memory: it is read off the film by the size gate's tracer (`qa_ob_hand_size.py check`, every drawing, hands inside the frame). The jobs and the status are mine. Nothing in the film is redrawn from this table until Tomas approves it (hands plan v3, step 3).

**Status.** `ok`: the canon's row at film size, nothing to do. `S4`: an insert, redrawn as a still first (plan step 4). `S5`: a hold to check against its row, still first (step 5). `POSE`: the row is right, the arm is not (a lump or a pole; step 6). `TEST`: a staging no viewer has passed yet. `TOMAS`: a choice that is his.

L and R are screen sides. The Client's watch is on his screen-right wrist; Sofía's pearl bracelet on her screen-left wrist.

## A. Wiring that changed since v1

1. **One wrist per person** (step 2, approved 8 Dec). The Client's sleeve ends under his white cuff, a bare wrist runs to the hand, the watch sits on it with a strap as wide as the wrist (`ob_hands.client_limb`, `WRIST`, on in v22 only). An insert draws the same wrist with `ob_hands.wrist` inside `ob_hands.insert_scale`.
2. **An insert's hand is the film's hand enlarged as one picture** (canon, 8 Dec): never a row called with a large `w` (7.2 at w 166 and 10.1's insert at w 171 came out with a hairline outline).
3. **Insert rows:** a tap is `canon_hands.tap_insert` (v10), a phone held up is `canon_hands.phone_insert` (v5), each from the frame's edge with the owner's own wrist.

## B. The jobs, shot by shot

| Shot | Who | Job | Rows drawn | Status | To do |
|---|---|---|---|---|---|
| 1.1 | Client | walks in, the roll's end in his L fist; R: reaches, catches the falling frame by its side, hangs it, lets go | `fist`, `quiet`, `palm` (reach), `clutch` (on the frame), `quiet` | TEST, POSE | the catch has not been seen by cold viewers since the grip moved to the frame's side (three rounds of the palm under it read "a waiter's tray"); the release drawing 17 points a straight arm at Don |
| 1.1 | Pam | types on her phone | `phone_grip` v4c, `point_t` | ok | |
| 1.1 | Sofía | holds the clipboard, the other hand hanging | `pinch` grip, `quiet` | ok | |
| 1.1 | Don | stands | `quiet` | ok | |
| 1.3 | Client | close: the roll in his fist, the other hand hanging | `fist`, `quiet` | ok | |
| 2.1, 2.2 | Client, Don | the handshake | Client `palm`, `fist` (roll), `quiet`; Don `palm`, `quiet` | ok | (the two palms meeting is the handshake: the one place two hands may be together) |
| 2.3 | Don | after the handshake | `palm`, `quiet` | ok | |
| 3.1 | Client | holds the plan open in both hands | `clutch` ×2 (`board_two`) | S5 | canon: a sheet that hides the wrists turns the hands into stamps; keep the board narrower than the forearms are apart. Hand check: both wrists hidden, his elbow in Sofía's hair |
| 3.1, 3.2 | Sofía | clipboard, the other hand hanging | `pinch` grip, `quiet` | ok | |
| 3.3 | Client | the roll again | `fist`, `quiet` | ok | |
| 3.7, 3.9 | Sofía | touches her pearl | `pinch` reach, grip, hold | S5 | hand check: the pearl sits on one hooked finger, thumb and index do not meet on it; her forearm enters from the frame's edge. 3.7 and 4.1: the SOFÍA badge is partly covered at two sample times (`qa_ob`) |
| 3.12 | Client | holds the roll up | `wrap_palm` | ok | |
| 4.1 | Client, Sofía, Don | stand | `quiet`, `pinch` grip | ok | |
| 4.2, 4.3 | Client → Don | hands the roll over; Don takes it | `wrap_palm` (both), `palm`, `quiet` | ok | hand check asked whether his palm is bigger than his fist: both are w 0.306 of his head, the rows differ in shape |
| 4.4 | Don | holds the roll | `wrap_palm`, `quiet` | ok | |
| 4.6 | Pam | looks at the shredder | `quiet` ×2 | ok | |
| 5.1 | Pam | "wait": a raised finger, the tablet in her other hand | `point`, `point_t`, `phone_grip`, `quiet` | POSE | the finger is at her ear (reads as a phone call; canon: a warning finger goes in front of the chest). My first fix pointed sideways and was undone |
| 5.4 | Client | checks his watch | `quiet` | POSE | the arm folds back to the chest: a lump elbow |
| 5.5 | Don | stands | `quiet` | ok | |
| 6.1 | Pam, Sofía | Pam types; Sofía turns the tablet to him | `palm`, `phone_grip`, `point_t`; `phone_grip`, `pinch`, `quiet` | ok | |
| 6.2 | Sofía | holds the tablet out to the Client | `phone_grip` v4c, `quiet` | S5 | hand check: the tablet hand shows no wrist and reads as nobody's; it is drawn larger than her other hand |
| 6.3 | Client | insert: taps the green button | `tap_insert` (old, from the L edge, no cuff) | S4 | `tap_insert` v10 from the bottom edge, his sleeve and cuff, the hand without the watch |
| 6.3, 6.4 | Sofía | insert: holds the tablet | `phone_grip` v4c enlarged | S4 | `phone_insert` v5 with her forearm and bracelet out of the nearest edge; her fingers and his must not touch |
| 6.5 | Client | stands | `quiet` | ok | |
| 6.7 | Sofía, Don | clipboard; Don stands | `pinch` grip, `quiet` | ok | |
| 6.8 | Sofía, Client | insert: she slips the CV into the pack he holds | Sofía `pinch` grip; Client `clutch` (w typed 32.5) | S4 | both cold viewers could not tell whose hand holds the pack: his cuff and sleeve on it, hers with the bracelet, both under `insert_scale` |
| 7.2 | Client | insert: taps his card on the terminal | `pinch` grip with the card (w typed 166, hairline) | S4 | the same `pinch` and card under `insert_scale`, his sleeve, cuff and watch from `ob_hands.wrist` |
| 7.4 | Don | a fist in the air | `fist`, `quiet` | ok | the pole arm was bent on 8 Dec; the hand check passed it |
| 8.2 | all four | stand | `quiet`, `palm` (Don), `pinch` (Sofía) | ok | |
| 8.3 | Don | talks, a palm out | `palm`, `quiet` | ok | |
| 9.1 | Pam, Sofía, Don | Pam with the bundle and the strip; Sofía's tablet; Don's palm | Pam `palm`, `pinch` hold, `wrap_palm`, `quiet`; Sofía `phone_grip`, `quiet`; Don `palm` | S5 | hand check, unsure: Pam's bundle hand reads as a dark blob, Sofía's tablet hand barely shows, Don's hand lies over the wall frame |
| 10.1 | Client | wide: a palm out, the strip falling | `palm`, `quiet` | ok | re-posed on 8 Dec (one forearm, the watch on the wrist) |
| 10.1 | Client | insert: the strip in his hand | `palm` with the strip lying on it (w typed 171, hairline; no watch, the cuff far down) | S4, TOMAS | canon: the object first and the fingers over it; a thing lying on an open palm is not a row. Proposed: `pinch` hold on the strip's end (the row exists), his wrist with the watch. Or keep the open palm and close the thumb over the strip, which is a new row and needs its test |
| 10.3 | Client | raises the watch to look | `quiet` | POSE | a lump elbow, as 5.4 |
| 10.4, 10.5 | Pam | holds the bundle | `palm`, `wrap_palm` | S5 | not looked at since the wrist change |
| 10.5 | Client | holds the strip up by his face | `pinch`, `quiet` | S5 | the strip is near his face: check it against "a face beats a gesture" |
| 10.4, 10.5 | Don | a palm out | `palm`, `quiet` | ok | |

Shots with no hand in the frame: 2.4, 3.4, 4.5, 7.3, 8.1.

## C. Counts

- ok: 22 rows of the table.
- S4 (inserts to redraw as stills): 6.3 ×2, 6.4, 6.8, 7.2, 10.1 insert.
- S5 (holds to check): 3.1, 3.7/3.9, 6.2, 9.1, 10.4/10.5 Pam, 10.5 Client.
- POSE: 1.1 release, 5.1, 5.4, 10.3.
- TEST: 1.1 catch.
- TOMAS: 10.1 insert (pinch on the strip, or a new row).

## D. What the gates do and do not see

The size gate measures a hand's width against its owner's head, its side, a phone's thumb and a card's distance from the pinch. On 8 Dec it printed 0 faults while the Client was not measured at all (a wrapper of mine hid his head from the tracer); it now fails with UNMEASURED when a person has no measured hand, and `plant_blind` proves it. No gate sees anatomy, outline weight or whether fingers wrap a thing: those are checked on the stills, beside the canon's sheet.

## State at the v22 master (8 Dec)

Tomas approved the hands as shown on the two all-hands sheets and the 540 draft 2 ("tvirtinam"). Changes after this
table was written, not yet folded into its rows:

- 6.3 / 6.4: Sofía holds the tablet in the canon's `hold_v5` (`hands_v10_insert`), her bracelet on the wrist, her
  forearm tapering to the blazer sleeve; the Client taps from the upper right (`tap_draw`), his fist beside the tablet.
- 6.8: the Client's `clutch` on the pack's edge, moved off the lettering.
- 10.1: the held-out hand with the thumb up (forearm just above level, `palm` row).
- The Client's cuff and watch sit close behind the hand (`ob_hands.SLEEVE_END`, `CUFF`, `WATCH`), the same in inserts.

Known and left as they are: the catch hand in 1.1 (cold viewers read "a fist under the plaque"), 3.1's left hand at
the frame edge, 5.1's finger near the ear, Pam's fist with the strips in 9.1 / 10.4.

Sound: `src/sound_ob_mix_v22.py` (vibes bed A at about 110 bpm, the cues of v19 on the v22 cut, new cues for 1.1 and 7.2).
Master: 1080 x 1920, 60.75 s, -14.0 LUFS, speech 21 of 21. Renders are not committed.
