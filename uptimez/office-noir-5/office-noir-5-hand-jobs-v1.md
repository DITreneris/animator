# Office Noir 5: The Red Thread — hand jobs v1 (29 Nov)

Every hand of script v4, listed before any is drawn (rules page, section 0, step 0). Rows are named from the job table in the canon repo's `docs/rules-hands-and-phones.md`; this file does not copy that page. **The canon hands page is not changed** (Tomas, 27 and 29 Nov): a job with no row is marked **pending** here and gets the silhouette test (three black silhouettes, 270 px, two cold viewers) before it is drawn. A hand not named below is `quiet`.

Setup for the film: `hands_lr.setup()` (mirror hands), `hands_v4.enable(phone="v4c")` with `ALL_V4C`, gloves in `hands_ps` glove mode (Mom's black, the cop's white), the film's own hand gate on every drawing.

## The table

| Shot | Who | Hand | Job | Row |
|---|---|---|---|---|
| 1.1 | Sofía | R | her phone, lit | `phone_grip` (v4c) |
| 1.1 | Mom, agent | R | the shut umbrella held like a sword | `handle_grip` |
| 1.2 | Mom, granny | L | the open umbrella's handle | `handle_grip` |
| 1.2 | Mom, granny | both | knitting: a needle in each hand | **pending: `knit`** |
| 1.3 | Sofía | R | the phone, insert, thumb off KEYS = OFFICE | `phone_grip` (v4c), her sleeve in frame |
| 1.4 | Sofía | R | the phone into her pocket | `grab` |
| 2.1 | Mom, agent | R | the umbrella's handle hooked on the roof, her weight on it | `handle_grip` (arm straight up: check the pole rule) |
| 2.3 | Mom | both | fingertips on the roof's edge | `clutch` |
| 3.1 | Mom, agent | both | the open umbrella pushed at the bonnet | `handle_grip` + `palm` on the shaft |
| 3.3 | Mom, granny | L, R | the umbrella; one needle moving | `handle_grip`; **pending: `knit`** (one hand) |
| 3.4 | Mom, granny | R | two raps on the bonnet with the shut umbrella | `handle_grip` |
| 4.1 | Santa Don | both | the trumpet | **pending: `trumpet`** (one hand on the valves, one under) |
| 4.2 | Santa Don | L | pulls his hat down by the brim | `clutch` |
| 4.3 | Sofía | R | the coin, dropped from shoulder height | `pinch`, then `palm` open |
| 5.2 | Sofía | both | the poison bottle held up to her teeth (the cork) | `grab` × 2, low on its body: the skull shows (30 Nov) |
| 5.2 | Sofía | L / R | b: the bottle by its neck after the pop; c: tipped over the glass, held by its shoulder, drops falling; the other hand `quiet` | `grab`; the cork in her teeth is a face job, not a hand |
| 5.2 | Sofía | R | two pills into the glass | `pinch`, her sleeve in frame |
| 5.3 | Pam-Cat | R | catches the robot's fork without looking; holds it, the tines toward her eye (short of it) | `quiet` while the arm rises, `grab` on the catch (hands_ps; the fork in the hand's own frame, the hand again on top). People: hands_ps only; Pam at the class sheet's female size (15 of 17) |
| 5.3 | Pam-Cat | L | hangs at her side | `quiet` (the canon's rest) |
| 5.4 | Mom, agent | both | two glasses swapped on the lit table under the umbrella's dome, black gloves at the stems | `grab` in a glove × 2: **canon row from 30 Nov** (Tomas changed the canon for this job) |
| 5.4 | Mom, granny | both | knitting again | **pending: `knit`** |
| 5.5 | the Client | R | lifts the glass to her, drinks | `grab` |
| 5.6 | the Client | R | his cheek on his fist | `fist` |
| 5.6 | Sofía | R | props him upright with one finger | `point` |
| 5.7 | Mom, agent | R | the open umbrella held out at 3/4, the board to us; her sleeve off the frame's left edge | `handle_grip` (v5b, umbrella_on5); the whisper row dropped (Tomas 30 Nov) |
| 5.8 | Father | R | slides the keys across the table, the ringed hand flat | `palm`, his sleeve and chin in frame |
| 5.9 | Sofía | L (screen) | v11: her gloved palm over the keys on the lit table, as Father's palm in 5.8a (the raised ring failed three cold rounds) | `palm` in a glove (canon row "A gloved palm over keys lying on a table") |
| 5.10 | Santa Don | R | on the door's edge, peering | `clutch` |
| 5.10 | Don, half-changed | R | one white glove on | `quiet` (glove) |
| 6.1 | Don the cop | R | feels the beard on his cap, pulls it off | `grab` |
| 6.2 | Don the cop | R, L | shakes the glove; the torch | `palm` (shake); `handle_grip` (torch) |
| 6.2 | Sofía | R | the keys up, then behind her back | `pinch` |
| 6.3 | Don the cop | L | the torch behind his back | `handle_grip` |
| 6.4 | Don the cop | R | pulls the booth's lamp down | `handle_grip` |
| 6.4 | the guards | both | hands clasped at the belt | **`clasp`** (episode row, 29 Nov, below) |
| 5.1, 6.x | the guards | both | hands clasped at the belt | **`clasp`** |
| 6.5 | Don the cop | R | round behind her, comes up with the keys | `pinch`, the owner in frame |
| 6.6 | Don the cop | R | the keys held up between them | `pinch` |
| 6.7 | Sofía | R | points at him, level | `point` |
| 7.1 | Sofía | R | asleep, the finger out; it knocks the cup | `point`, then `quiet` |
| 7.2 | Mom | both | knitting, in colour | **pending: `knit`** |
| 7.3 | Don | both | pulls his vest straight | `clutch` × 2 (the vest's hem) |
| 7.4 | Pam | R | sets a cup down | `grab` |

## Episode rows (tested)

| Job | Shape | Test |
|---|---|---|
| `clasp`: a guard's hands clasped at the belt | one `fist`, the other `palm` over it (`hands_ps` through dh_cast's FRONT_HAND/BACK_HAND hooks, the front hand x1.15), elbows out; `on5_board_b05.guard_clasp` | silhouettes round 1 (hanging / hips / the old pose) and 2 (hips / hanging / clasped): split, the clasp is invisible in a silhouette; round 3 (Tomas: "rankos matomos"), the drawn pose at 270 px: 2/2 "a bodyguard, hands clasped low at the belt, not crossed arms" (29 Nov) |

## Pending rows (4)

| Job | Where | Why it has no row | Test |
|---|---|---|---|
| `knit` | 1.2, 3.3, 5.4, 7.2 | two thin tools, one per hand, tips crossing; `pinch` twice may read as two pens | three silhouettes: needles crossed low at the lap; needles high with the knitting hanging; one hand only moving |
| `trumpet` | 4.1 | an instrument at the mouth, two hands; near `handle_grip` but the prop is at the face (no prop over the face: the bell points down and away) | three silhouettes: side on, bell down; three-quarters; one-handed |
| ~~`hush`~~ | 5.3 | **cut from the script (Tomas 30 Nov).** Drawn without the silhouette test first (a fault: rules §0 step 2): v1–v3 failed an outside review and a cold test (a hand at the mouth, a target by the shoulder folding the arm: the canon's own Gestures and Arm notes). An open-hands vanish (`spread`) failed too and was cut. No row; the canon page is not changed | not run |
| umbrella as a hook (2.1) | 2.1 | `handle_grip` exists, but here the arm hangs her whole weight straight up | not a new row if the still passes: the elbow bent 20° or more, or it is a pole |

## Not hands, but checked with them

- **Feet:** the keys caught on Sofía's shoe (5.9) and the granny's foot in the air (3.3) are leg poses; planted foot rule applies.
- **Faces:** teeth on the cap (5.2), the wink (5.3), the beard's snap (4.3): no hand or prop over an eye in a reaction shot.
- **Inserts:** 1.3, 5.2 (pills), 5.8, 6.5 each keep the owner in frame (a sleeve, a chin, a shoulder); none is a hand alone mid-frame.

## Next

1. Tomas's notes on this table.
2. Silhouette tests for `knit`, `trumpet`; a still for the hook in 2.1.
3. The film's hand gate reads this table by shot; a hand not on its shot's list fails.

## Added 29 Nov (the umbrella prop v2, `src/umbrella_on5.py`)

| Shot | Who | Hand | Job | Row |
|---|---|---|---|---|
| 1.2, 5.4 | Mom | R | the thumb on the umbrella's press button | **pending: `press`** |
| 5.4 (agent) | Mom | R | leaning on the umbrella as a cane, the palm over the duck's head | **pending: `cane`** |
| 5.4 (closing) | Mom | L | doing up the strap | `pinch` |
| every grip | Mom | R | the handle: back of the hand behind it, fingers in front, sleeve and wrist in | `handle_grip` (of_cast), glove 0.24 grey |

## Silhouette tests (29 Nov)

- `trumpet`: tested (`tests/on5_silhouette_trumpet_v1.md`): pose 2, level, the mouthpiece at the mouth, one hand on the valves, the other under the bell; read as playing 2/2. Hands themselves not read (2/2): the Santa sleeves get fur cuffs in Don v2. Row: **trumpet (level)**, episode table only; the canon page is not changed.
- `doff` (29 Nov, Don v3): the bow (4.3) read 0/2 three times (v1, v2 squash; v3 hip turn), so the gesture changed (Tomas: the hat off). Silhouette test, 3 variants, 2 cold viewers: **raised above the head** read as "hats off, thanks" 2/2; held out to the side read as "passing the hat for tips" 2/2 (a possible coin gag, not the bow); at the chest read as nothing 2/2. Row: **doff (raised)**, `grab` on the brim's middle; episode table only.
- `torch` on the shoulder (Don v3): `handle_grip` (canon v5b) at the chest, the torch over the shoulder; cold 1/2 ("clutched to the chest", "a baton").
- The beard's contacts (Don v3): pinched by its elastic (`pinch`) 2/2; wound on the torch 2/2; over the cap badge 1/2; Sofía's shoulder 0/2 ("glued to her chest"), so it now hooks on her earring (Tomas), not yet tested.

## Added 7 Dec (scene 7 on the S8 office, the loop's frame 0; supersedes the 7.x rows above)

| Shot | Who | Hand | Job | Row |
|---|---|---|---|---|
| 7.1 | Sofía | L (near the mug) | asleep, the finger out; it knocks the mug | `point` (unchanged) |
| 7.1–7.5, 7.2 | Mom (office look, behind the glass) | both | knitting: one needle in each hand, the tips crossed over the piece (`_knitx7`) | **pending: `knit`** (the "crossed" variant of its silhouette test) |
| 7.3a | Mom | both | the leash's tug: one flick of the wrist, her hands stay on the needles | `knit` (no new shape; ticks by the wrist) |
| 7.3b | Don | both | pulls his vest's lower edges down over the stain | drawn `fist` × 2 (don_ps's "vest" hands) in place of `clutch`: the fists on the hem read at 270 px |
| 7.4 | Pam | R | her blue mug held (ep 12), coming in | `cup` (pm_ps, the hand redrawn over the mug) (replaces "sets a cup down, `grab`") |
| 0.0a | the granny | both | knitting on the bench | `knit` (pending, as 1.2) |
| 0.0a | Sofía (mirrored, the frame's edge) | near | her lit phone | `phone_grip` (v4c), as 1.1 |
| 0.0b | the granny | R | takes her umbrella, stood as a cane beside her | `handle_grip` (v5b) |
| 0.0b | the granny | L | the knitting, held | `knit` (one hand) |

**The hand count** (`src/on5_hand_count.py`, 7 Dec): 7.1, 7.3a, 7.5a hold one hand per wrist; 7.2, 7.3b and 7.5b draw no hands through `hands_ps`. In 7.4 (Pam's cup hand, 4 draws) and 0.0a/0.0b (the granny's hands, 2 draws each), the stacks are the same shape, size and place: the hand is drawn again over its prop (the mug, the needles, the crook), so each wrist shows one hand (crops checked). Mom's hands behind the glass and Sofía's are drawn by `hands_v4`/their rigs, which the counter does not see; the crops show one hand per wrist.
