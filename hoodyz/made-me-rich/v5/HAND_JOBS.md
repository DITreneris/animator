# My AI Made Me Rich v5: hand jobs (step 0 of the hands canon)

13 Dec 2026, before any hand is drawn. Canon read first: DITreneris/uptimez `docs/rules-hands-and-phones.md` on main (`0ff0e5f`, 12 Dec).

**Rules and lessons that apply:**
- the rules page's section 0, steps 0–7: list the jobs, name the row, a new job gets a silhouette test, measure the gaps, a still before a render, a check that reads the picture (`canon_picture.check`), a 10 fps strip, three misreads change the gesture;
- "Anatomy first": with the elbow below a raised hand, the thumb is up;
- "The arm": the elbow stays low, and the bend stays inside the 74–145° corridor;
- lessons 249, 250, 253 and 254 (hand gates that counted names and missed what they should catch) and 289 (holds and throws).

**Which hands draw what.** People's hands are the canon `hands_ps` rows through `comfort-zone/cast_cz2` (it loads `/home/claude/uptimez/src/hands_ps.py`), with `canon_hands.setup()` at the current edition, since this is a new film. MY AI's hands are its own rig's (`myai.hand`, two-segment arm, `hand_at`). For pinch jobs it gets the series claw Tomas asked for in Photo Booth: `props.claw`, four states (open, contact, grip, release) on the prop sheet.

| Shot | Who | Hand | Job | Row |
|---|---|---|---|---|
| 0 / 1 | Hoody | both | hugs the piggy bank | **Film row (silhouette tests 13 Dec, round 2: colour 2/2):** the pig hugged sideways on his hip, the snout clear of his body; one `palm` over its back, one `under` beneath it; drawn in two passes (rig, pig, the rig's own arms again over it). Not in front of his chest: there it vanished 0/2 |
| 0 / 1 | MY AI | right | pulls the $100 out of the slot | claw `pinch` (prop sheet). This is also the seam's measured hand: same pose as shot 14 |
| 1 | MY AI | right | holds the bill up, "Trust me." | claw `pinch` |
| 2 | MY AI | right | feeds the bill into the laptop (insert) | claw `pinch`, the forearm from the frame edge |
| 3 | Hoody | right | leaps for a high five | `palm`, elbow low, the thumb toward the head |
| 3 | MY AI | both | passes his palm, shuts the laptop, tucks it under its arm | rig `palm` on the lid; the carry under the arm is the rig's own (check the reach at 0.6) |
| 4 | Hoody | right | his palm still up, in the empty room | `palm` (hold) |
| 5, 13 | Hoody | left | holds the cup on the steps | `wrap_palm` (a hold that must read) |
| 5, 13 | Hoody | right | rests on his knee | `quiet` |
| 5 | passer-by | one | drops the coin | `pinch` then `palm` (let go): forearm and sleeve from the top frame edge, never a floating hand |
| 6–8 | MY AI | both | on the wheel | rig's own grip on the wheel (measured to the rim) |
| 6–8 | Eva | screen-left | films from the passenger seat | the rig's phone grip (`eva2` 'film', unchanged) |
| 6–8 | Eva | screen-right | on the door or her lap | `quiet` |
| 8 | MY AI | right | picks the coin out of his cup | claw `pinch` |
| 8 | MY AI | left | thumbs-up | rig's thumb (Photo Booth's thumb v5b as the reference, its "middle finger" fault in mind) |
| 8 | Hoody | left | holds the cup up to it | `wrap_palm`, the elbow low |
| 9, 10 | MY AI | right | holds the coin up; drops it into the slot (insert) | claw `pinch` |
| 10 | MY AI | left | pulls the lever | rig's grip round the ball (`wrap_palm` logic) |
| 11 | women | one each | sweep MY AI off | **Film row (round 2: 2/2):** each holds one of its hands in a `fist` and they swing it up between them, its arms out and its feet off the ground. **R3-A:** apart, the robot level, three phases by bending their elbows (155/142/133), the fist drawn again over its hand |
| 5, 11 | women | one each | A: a cocktail glass at chest height; B: a small handbag hanging from her hand | the glass: `fist`, the stem along the raised forearm (Office Noir 2 row); the bag: `fist` with the strap in it (the hanging-soft-thing row); drawn by `women.py` with the series mitt shapes |
| 11–13 | Eva | one | holds the robot's gold shades | `pinch` (the glasses-frame row) |
| 13 | Eva | screen-left / right | sits down beside him, still filming; the shades in the other hand | phone grip / `pinch` |
| 14 | MY AI | right | pinches the $100 out of his cup | claw `pinch`, the measured seam hand |

**The two new jobs were tested on 13 Dec (`silh/RESULTS.md`):** the hug and the swing passed in round 2. Both are rows for this film; adding them to the uptimez canon is Tomas's call.

**Eva's phone (Tomas 13 Dec):** it stays. `eva2` is not changed; Eva films in every shot she is in.
