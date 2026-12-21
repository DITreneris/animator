# Season 2 · Don's faces, planned for the season (v1, 21 Dec 2026)

Tomas, 21 Dec: "dar noriu Don įkelti veidų išraišką, suplanuok visam sezonui" → the Gemini library v2, merged into
`DITreneris/uptimez` main (PR #62): `the-blueprint/rough_work/pic_hands/don_gemini/library_v2/faces/`, catalog
`docs/don-faces-library-v2.md`, 90 faces (`cut/<n>.png`, `cut/faces.json`). Paper: nothing drawn here.

## 0. How a film uses them (as E16 built it)

`rv_don_faces.py` (animator `uptimez/src`) lays a cut face on the rig's own head, in the rig's face frame, so it turns
with the head; a `SCHEDULE` per shot and time; modes `full`, `upper` (the film's mouth kept), `talk` (a closed / half /
open triple picked by the lip-sync's viseme), `_m` mirrored. Opt-in: an empty schedule draws as before. E16's rules
hold: **every Don face in a film from Gemini (one style)**; a blink (102-113) only on a face held ≥ 1 s, picked by its
brows and mouth; **angry brows** (30, 31, 36, 39, 40, 51, 61) only where Don is angry or scheming (E16: read as anger 3/3).

**D79 (draft, for Tomas):** the season looks grill (21 Dec, pick 4) allowed a Gemini face only on held close-ups,
because rule 9's twist close-ups need pupils that travel. **Don is the watcher in no twist** (the watchers are Father,
the Client, Pam, Sofía), so for Don the E16 method applies to every shot: Gemini faces on the code rig, talking
triples, gaze faces, blinks. Pick 4 stays for the watchers. *Needs Tomas's word: it widens pick 4 for Don.*

## 1. Don's face arc (one line per act)

| Act | Episodes | Don's register | Core faces |
|---|---|---|---|
| I · the star | 01-09 | pride that believes itself | PROUD triple 75-77, THAT'S ME? 101, PLEASED UP 98, FAKE CONFIDENCE 116, DOUBLE TAKE 115 |
| II · the pitied | 10-12 | wounded, then scheming | HEARTBROKEN 53, BEGGING triple 72-74, INVESTOR triple 81-83, SCHEMING Q 87-89 |
| III · the house | 13-18 | power, then the fall | COMMAND 40, SCHEMING 36, CAUGHT triple 69-71, SMILE FADES 114, DESPAIR 41, TEARY 42 |

## 2. Per episode (Don's beats from the season sheet v2 → the faces)

| Ep | Don's beat | Faces (numbers) | Gap |
|---|---|---|---|
| 01 | released (his E01 keys) | — | — |
| 02 | the interview makes him a star; the halo slips; Mom's "DONNIE!" | **RISEN 120** (the halo); talk PROUD 75-77; THAT'S ME? 101; halo slip DOUBLE TAKE 115; Mom: CAUGHT 69-71 → SHOCK DOWN RIGHT 119 | — |
| 04 | the sale in full; "Want to be found?" (L10); the contract wraps his shoes; his thumb on Approve (G4 plant) | L10: FAKE CONFIDENCE 116 → talk PROUD 75-77; shoes: SHOCK DOWN RIGHT 119; Approve: **APPROVED 121** (held: blink 123) | — |
| 05 | MENTIONED 0 → 1; stamps his own forehead | SHOCK READING 99 → THAT'S ME? 101 → PLEASED UP 98; the stamp: DIZZY 57 | — |
| 06 | sale two: the handshake slips when Pam steps away | talk PROUD; SMILE FADES 114; FAKE SMILE 49 | — |
| 07 | *THE CUSTOMER*: a thousand mentions, one person | SHOCK READING 99; DENIAL 38 | — |
| 09 | plays Father, then bows alone; the selfie with the memorial portrait (watched by Father: D64) | playing Father: **FATHER IMPRESSION 122**; bow: PROUD closed 75 + blink 113; selfie: FAKE SMILE 49, WHISTLE 64 | — (the twist's eyes are Father's, not Don's) |
| 10 | the VIP rope shuts on him, opens after the keys | HEARTBROKEN 53; BEGGING 72-74; keys: RELIEF 45 → LOVESTRUCK 47 | — |
| 12 | the car pitch (D13) to Father | talk INVESTOR 81-83; SCHEMING Q 87-89 | — |
| 13 | the approval delay; his pat rolls the robot off; Pam's first bet | CONCENTRATE 100 → COMMAND 40 (angry: allowed); pat: PLEASED DOWN 97 | — |
| 14 | on Ruby's show: the robot will replace any mechanic | talk PROUD 75-77; SCOFF 35 | — |
| 15 | feeds the pages into the signature machine | SCHEMING Q 87-89; SUPPRESS 48; WHISTLE 64 | — |
| 16 | the Client reads his thumb; Father's hand pulls the fob back | SCHEMING 36; CAUGHT 69-71; BUSTED LEFT 93 | — (E16 *Approved.* of season 1 built this library) |
| 17 | approves his own defeat; Pam wins the car | DOUBLE TAKE 115 → DESPAIR 41; the car: HEARTBROKEN 53 → TEARY 42 | — |
| 18 | the arrest on air; the throne to Sofía; Pam drives off | RELIEF WATCHING 96; ENVY 51 (angry: allowed); Pam drives: SNIFFLE 44 → TENDER 46 | — |

Not in: 03, 08, 11 (Don is not in their beats on the sheet; add him only if a board puts him in a frame).

## 3. Ordered and in (21 Dec): 120-123, `DITreneris/uptimez` PR #63

Sheet E, both takes kept; Tomas's picks 1, 1, 2, 1. Gemini numbered the cells 110-113 (taken): renumbered 120-123.
**G4: every Approve of season 2 is 121 APPROVED** (a satisfied smile, not the bored one ordered; held ≥ 1 s: 123).

The order as sent:

1. **RISEN** (E02): eyes up, serene, soft smile, level brows, NOT angled toward the nose.
2. **APPROVED** (G4, every Approve): bored, half-lidded, mouth flat, eyes on the button below (down right as seen).
3. **FATHER IMPRESSION** (E09): heavy lids, mouth a straight line, chin down; Don's own brows, NOT angled toward the nose.
4. **APPROVED** blink: shut eyes, the same flat mouth (for the held Approve).

## 4. Rules for the season

- The face library is asked first (plan v4 §4, stage 0): a face is ordered only for a beat no number covers.
- One Don face per beat, held ≥ 0.4 s; a talking beat uses its triple; a face held ≥ 1 s gets its matching blink.
- Gaze faces (90-101, 118-119) are picked by where the other person stands in the shot (left/right as seen); `_m`
  mirrors one if the side is wrong.
- Every episode's stage 3 lists its Don faces by number in the scene file (the schedule), and a closing step adds any
  new face to `faces.json` and the catalog.
