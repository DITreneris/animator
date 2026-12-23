# Season 2: the new faces (v1 → v2, 22 Dec)

Tomas's picks from the character grill of 22 Dec:
- the main cast already exists, so new faces come first;
- each neighbour has one wish and one tic;
- each face is built on our rig and then painted by Gemini;
- Mr. Vale's look is the scarf and the tablet;
- each face gets 6 poses and 4 faces;
- names appear in these docs only.

Work frames: `new_faces_s2.py` draws `new_faces_s2_v2_lineup.png` (Don and the Client stand in for scale) and `new_faces_s2_v2_feed.png` (the canon wide shot at feed size). The PNGs are not committed. Gemini is ordered only after Tomas says "tinka".

## The one rule for all four

Every new face wants to be **noticed**. This is the D91 spine: everyone sells, buys or begs for recognition, and the product is called FIND. Each face shows that wish through one physical tic, the same tic in every scene. Nothing is written on screen (D81), so the costume and the tic must say who they are at 270 px.

## The cards

| | BENNY, the baker | DR. OTTO, the dentist (was the tailor) | FLORA, the florist | MR. VALE, the ad man |
|---|---|---|---|---|
| Where he/she is in the plan | Neighbour #1 (E04 *The First Contract*). Returns in Don Sells #3 (E08: "Nobody found me." / "Did you buy Premium?") | Neighbour #2 (E05: comes up about the banging; at the end the THUMP jumps his drill downstairs) | Neighbour #3 (E06 *Same Again*, plate 3: the sale on screen) | Three inserts after E09 (D89). The card goes from Ruby to the Client in E03 |
| Wish | that a passer-by would notice his bagels | that someone would book a check-up | that her shop looks right, so people walk in | that the Client never says "enough" |
| Contradiction (audit 22 Dec) | a giant nobody sees | the brightest smile in town, nobody books him | fixes everything but her own curl | sells being found; nobody can find his agency |
| Signature detail | one flour handprint on the apron | the sparkle on his own tooth | one lock that springs out of the scarf | one white speck on the suit, in a new place each time |
| Tic | waves at people who don't see him | looks at your teeth, not your eyes (to Don's sales smile: "Open.") | straightens crooked things, even when they are someone else's (like Pam) | brushes dust off a shoulder that has none |
| Silhouette at 270 px | white, wide, a paper cap | light blue, the head mirror, a white grin | green apron, a pink headscarf with a knot on top | slim and dark, one teal stripe (the scarf) |
| Base rig (code) | `dh_cast.repairman` (the Client's heavy rig) in white, a flour apron, a red neckerchief | `kit.person` (Father's and Don's base): light-blue scrubs (Benny owns white), head mirror on a band, mask down under the chin, a too-white smile | `host_s2.host` (the series' female rig), option FLORA: brown bob, headscarf, sage apron, a sprig in the pocket | `kit.person` at Don's height, drawn 0.86 narrower, slick black hair, a charcoal suit, a black shirt, the scarf |
| Prop (prop row) | a bagel | the dental mirror | her crooked sign (a flower drawn on it, no letters) | the tablet (a picture that keeps getting bigger) |
| Second use (D93) | E04 + Don Sells #3 + the bagel kiosk in hall and street shots | E05 + Sofía Sells (from E10) + Don's smile gags (G4's APPROVE grin) | E06 + Sofía Sells + flowers for the terrace and the studio | The Ad #1–#3 + Ruby's studio (her friend in the audience) + the Client's CEO office |
| Not the joke | — | — | — | D89: he is gay, and that is never the joke. Only Ruby knows (S14). His costume makes no comment on it |

**Lesson 244 check:** none of them shares a colour pattern with the main cast.
- Benny's white is the baker's coat. It is a different shape from the Client's white T-shirt, which is short with bare forearms.
- Flora has no long hair and no gold drops, so she doesn't read as Ruby or Sofía.
- Vale is dark like Father, but has black hair and teal instead of grey and red velvet.
- Dr. Otto is the only one in light blue.

## The library each face gets (6 poses + 4 faces)

| # | Pose | Hand job (rules page row) | Status |
|---|---|---|---|
| P1 | stands | `quiet` ×2 | row |
| P2 | walks in (caught mid-step) | `quiet` ×2; legs: walk | row |
| P3 | talks, one hand open | `palm` | row |
| P4 | signs the contract (the S template, D88) | the pen: `pinch` v9.1 `grip`; the sheet flat on the counter | row |
| P5 | hands over / takes an item (the general hand-off row, D93) | `sheet_hold` or `grab` by the item | row |
| P6 | the tic | Benny: a wave (**new row**, three silhouettes first: it must not read as "excuse me"). Dr. Otto: tips a chin up with one finger to look in (**new row**; contact with another rig). Flora: the sign straightened with both hands (`board_two`, row). Vale: two fingers brush his shoulder (**new row**) | 3 new rows |

Vale has no P4 (he never signs). He gets the tablet held up to the Client (`sheet_hold`, row) and the "bigger" gesture: both hands spread apart (**new row**).

Four faces each, picked by the sale's beats (audit 22 Dec; the count stays Tomas's four):

| | neutral | Don appears | the sale moment | APPROVE |
|---|---|---|---|---|
| Benny | hopeful | lights up | excited | a big smile |
| Dr. Otto | the smile | stares at Don's teeth | "Open." | the smile, brighter |
| Flora | kind | spots a mess | fixes Don | relief |
| Vale | arrogant | ignores him | hidden worry | fakes not caring |

Eyes for Gemini (Don = 100 %): Benny 90 % (lid 10 %, hopeful), Dr. Otto 90 % (lid 0 %, the professional stare), Flora 95 % (lid 10–15 %, worried), Vale 75 % (lid 40 %, arrogant). The series' eye technique, no anime shine.

**Four new hand rows** before anything is drawn: Benny's wave, Dr. Otto's chin tip, Vale's brush, Vale's "bigger". Each gets three silhouettes at 270 px and a blind 2/2 before its row goes onto `docs/rules-hands-and-phones.md`.

## v2 (audit of 22 Dec, Tomas: "improve"; Vale keeps the scarf)

The silhouette is ours (code), the face, eyes and hands are Gemini's: a painted belly or stoop that the rig lacks
would drift off every pose frame.

- Benny: a belly wider than the chest (a pear, not the Client's trapezoid), one flour handprint.
- Otto: v2's old tailor head was rejected ("bloga galva"), and Tomas swapped the trade: **Dr. Otto, the dentist** (22 Dec).
  Same body as Don's base at an adult ratio, no glasses (the audit's "targets"), the head mirror and the grin carry him.
- Flora: a shorter apron with a waist tie, the knot off centre, the loose lock, freckles.
- Vale: 8 % taller than Don (Tomas's "tall"), the head a little longer, chin up, hair combed back with grey temples,
  one brow raised, a long nose, built shoulders, the jacket's vent. The scarf stays (Tomas, 22 Dec: the card's mark;
  a narrow tie does not read at 270 px).
- Refused: 24 hand shapes per character (the canon has one hand; new shapes go through rows).

## The Gemini order (after "tinka" on the lineup)

0. **Heads first** (audit): six heads side by side at one size, Don and the Client attached as reference only and
   never repainted; the four new heads painted on our work frames. Bodies, then hands, after the heads pass the
   canon test (next to Don, no second artist). Tests: silhouette in black, face without costume, 64 px.

1. **Look sheet**, one for the three neighbours (D92) and one for Vale:
   - Attach the work frame P1 from the lineup and `host_s2_ruby_v2_sheet.png` as the style reference.
   - Gemini repaints the look and the faces only.
   - The hands stay ours until the pose paints.
2. **Pose paints**, one work frame per pose (ruby-poses v2 rule: each pose on its own frame).
   - Paint the existing rows first: P1–P5.
   - P6 waits for its row.
3. **Faces**: four per person, cut by `cut_s2_hands.py`'s pattern. Order: the baker first (E04 is the first production episode), then Dr. Otto, the florist and Vale.

## Still open

- The operator and the passer-by: no character, the same method.
- Voices: chosen by ear at the lines stage.

## Heads picked (order 14, Tomas 22 Dec)

Three takes came back (`gemini-orders/s2-new-faces/14_heads_gemini_A.png`, `_B.png`, `_C_picked.jpg`). **Tomas: all four
from take C** ("tinka Vale išblyškęs, čia C"). C moved the bodies least (mean difference 3.5 against 7.2 / 8.7) and sits
best next to Don and the Client. Accepted with it, below the chin:
- Benny's neckerchief is a red **triangle** over the bib, the knot at the throat (the rig now draws it: `benny`);
- Flora's hair falls to her shoulders (the rig draws a back panel: `FLORA_HAIR_LONG`).
Refused from A: Benny's big round red nose with the thick moustache (too close to a famous plumber).
Next: the four faces per person (prompt 14b) on take C, then the bodies.
