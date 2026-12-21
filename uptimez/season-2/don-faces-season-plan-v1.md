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

## 2. The season's distribution, for variety (v2, 21 Dec)

Tomas: "paskirstyk DON veidus visam sezonui pagal įvairovę, kad būtų nesikartojančių ir DON vaidyba atsiskleistų".
**The table is `don_faces_season_v2.py`; run it: it fails on any repeat.** Every single face appears **once** in the
season (49 of them); a face repeats only by design: **121 APPROVED is every Approve (G4)**, with its blink 123. Talking
triples are Don's **voices** (8 exist): each episode's voice is new, except PROUD, his on-air salesman voice, in the
interview and the two sales (02, 04, 06), on purpose. A face not on the list is a board's to ask for, from the reserve.

| Ep | Act | Beat → face | Voice (triple) | Blink |
|---|---|---|---|---|
| 02 | I | the halo: RISEN on the robot's screen → **120 Risen**; sees himself on Ruby's monitor → **101 That'S Me?**; the halo slips → **115 Double Take** | PROUD 75-77 | — |
| 04 | I | before the pitch, chest out → **116 Fake Confidence**; the contract wraps his shoes → **119 Shock Down Right**; Approve (G4 plant) → **121 Approved**; walks off whistling → **64 Whistle** | PROUD 75-77 | 123 |
| 05 | I | MENTIONED 0 -> 1, reading it → **99 Shock Reading Up Right**; in love with his own mention → **47 Lovestruck**; the stamp on his forehead → **57 Dizzy** | SMITTEN 78-80 | 104 |
| 06 | I | the handshake, held → **49 Fake Smile**; it slips when Pam steps away → **114 Smile Fades**; looks at his own hand → **94 Suspicion Down Right**; Pam back, the deal holds → **45 Relief** | PROUD 75-77 | — |
| 07 | I | a thousand mentions, one person → **61 Brain Freeze**; refuses it → **38 Denial**; Father taps himself: Don suspects → **33 Suspicion**; looks at Father sideways → **92 Disapproving Left** | — | 108 |
| 09 | I | playing Father → **122 Father Impression**; bows to the empty hall, basking → **98 Pleased Up**; the selfie: a glance at the portrait → **118 Pleased Glance Left**; posing, tongue out → **100 Concentrate** | — | 105 |
| 10 | II | waiting at the rope → **56 Exhausted**; the rope shuts on him → **53 Heartbroken**; the keys in his hand → **97 Pleased Down** | BEGGING 72-74 | 110 |
| 12 | II | the sign above: will it fall? → **95 Suspicion Up Right**; the car in his head → **65 Hungry**; the pitch lands: Father's money → **36 Scheming** | INVESTOR 81-83 | 109 |
| 13 | III | APPROVAL REQUIRED, again: bored → **55 Yawn**; thinks under pressure → **39 Concentrate**; strike! → **40 Command**; Approve → **121 Approved** | — | 123 |
| 14 | III | on Ruby's show: mechanics? → **35 Scoff**; rolls his eyes at the wrench → **34 Eye Roll**; to the camera, after the put-down → **117 Deadpan Camera** | SCHEMING Q 87-89 | 103 |
| 15 | III | feeds the pages, hiding glee → **48 Suppress**; feeding: the stack → **90 Glance Down Left**; nearly sneezes on the papers → **62 Pre Sneeze**; the sneeze, held in → **63 Sneeze** | — | — |
| 16 | III | the Client reads his thumb → **93 Busted Left**; Father's hand pulls the fob back → **31 Seething**; the fob on the table again: sour → **60 Sour**; Approve → **121 Approved** | CAUGHT 69-71 | — |
| 17 | III | the Client oils the wheel → **30 Rage**; Approve: his own defeat → **121 Approved**; the robot rolls out on its recoil → **41 Despair**; Pam wins the car → **43 Sobbing**; the car keys go → **42 Teary** | — | 110 |
| 18 | III | the arrest on air, watched → **96 Relief Watching**; the throne to Sofía → **51 Envy**; the counter stops → **91 Look Down**; Pam drives off: his car, not her → **44 Sniffle** | — | 113 |

**The arc this makes:** Act I shows him basking (RISEN, THAT'S ME?, LOVESTRUCK, PLEASED UP) and the first cracks
(SMILE FADES, DENIAL, BRAIN FREEZE); Act II the wound and the greed (HEARTBROKEN, EXHAUSTED, HUNGRY for the car,
SCHEMING); Act III power gone sour (YAWN at the robot's delay, COMMAND, SEETHING, SOUR) and the fall (RAGE, DESPAIR,
SOBBING, TEARY, and a SNIFFLE as Pam drives off in his car).

**Reserve** (unused, for the boards): 32 DISGUST, 37 BUSTED, 46 TENDER (never at Pam: canon, he never knows), 50 GUILT, 52 BEGGING (still), 54 SLEEP,
58 KNOCKED OUT, 59 NAUSEOUS; voices ASLEEP and IN LOVE.

**Two proposals inside the table, not picks:** E15's near-sneeze on the signature pages (62 → 63) is a new small beat:
it must pass E15's load rule (A + one B) or go; if it goes, E15 takes 37 BUSTED from the reserve. E13's YAWN at
APPROVAL REQUIRED plays the approval delay as boredom, not tension.

v1's per-episode table follows as the first pass (superseded by the table above).

## 2a. First pass (v1)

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
