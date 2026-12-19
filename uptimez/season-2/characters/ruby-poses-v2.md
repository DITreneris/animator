# Ruby: the season 2 hand poses (v2, 16 Dec)

Picked by Tomas from his two Gemini pose sheets (`ruby_gemini/ruby_gemini_poses_A24.png` = A, `_B30.png` = B).
Each pose has a **work frame of our Ruby** in `ruby_work_s2/ruby_Rxx.png` (1080x1920): our rig, face, outfit and set,
the arms by IK, the props at the hands, and **her gold watch on her right wrist, always** (Tomas: the watch stays).
Board: `ruby_work_s2/ruby_s2_poses_board.png`. This page replaces v1's pose table; v1's three prompts stay as they are.

**One rule learned on 16 Dec:** paint each pose on ITS OWN frame. All six first paints were made on the G2 frame (the
watch check), so they carried its OFF AIR face; the ON AIR face was put back afterwards (`ruby_gemini/paints_v1/`).

## The poses

| ID | Pose | Face | Set | First use | Hand job | Status | Gemini source |
|---|---|---|---|---|---|---|---|
| R01 | mic at her chin | onair | studio | all | wrap_palm | painted | B P2a |
| R02 | mic held out to a guest | onair | studio | E1, E2 | wrap_palm | painted | B P3 |
| R03 | mic, cue cards at the hip | onair | studio | studio | wrap_palm + sheet_hold | painted | B P4 |
| R04 | mic, presenting with an open palm | onair | studio | E1, E2, recaps | wrap_palm + palm | frame | A P6 / B P10 |
| R05 | mic, one finger up (breaking) | breaking | studio | recaps, finale | wrap_palm + point | frame | A P8 / B P11 |
| R06 | mic, OK sign | onair | studio | LIVE gag | wrap_palm + OK (new row) | frame | A P12 / B P12 |
| R07 | mic, thumbs up | onair | studio | E2 (Don) | wrap_palm + thumb | frame | A P11 / B P13 |
| R08 | mic, hand on the hip | base | studio | studio | wrap_palm + hip (new row) | frame | A P5 |
| R09 | "Good morning!" wave | onair | studio | the opening | palm, row 32's arm (new row: wave) | frame | A P10 / B P19 |
| R10 | shocked palms (the wine) | breaking | terrace, stained | E3 | palm x2 | frame | A P9 / B P9 |
| R11 | arms crossed (off air) | offair | studio, LIVE off | LIVE gag | arms crossed (new row) | frame | A P13 / B P15 |
| R12 | a finger at her chin (Don, the odd insect) | dead | studio | E2 | point + arm across (new row) | frame | A P14 / B P14 |
| R13 | the watch check | offair | studio | LIVE gag | quiet (wrist turned) | frame | A P15 / B P20 |
| R14 | the coffee sip | base | studio | the morning show | handle_grip | frame | A P16 |
| R15 | wine glass, a hand on the table | onair | terrace, champagne | E3 | grab (stem) + palm | painted (studio) | A P17 / B P8 |
| R16 | lipstick and the mirror (off air) | offair | studio, LIVE off | LIVE gag | clutch + pinch (new row) | frame | A P18 |
| R17 | a call, the hand on the hip | base | studio, LIVE off | Father, the producer | phone_grip at the ear + hip | frame | A P21 |
| R18 | heart hands | onair | studio | E1 end, the Client | heart (new row) | frame | A P24 / B P29 |
| R19 | shh | base | studio, LIVE off | the romance, off air | point at her own lips (new row) | frame | B P28 |
| R20 | "no comment": stop palm | rage | studio | finale, Sofia | wrap_palm + palm | frame | B P27 |
| R21 | blowing a kiss | onair | studio | sign-off, the Client | palm at the lips (new row) | frame | B P18 |
| R22 | reading the sheet (breaking) | breaking | studio | finale: the arrest | board_two | frame | A P7 / B P16 |
| R23 | a laugh behind her hand, the mic | onair | studio | E2 (Don's jokes) | wrap_palm + palm over the mouth | frame | B P17 |
| R24 | the palm on her chest ("me?") | onair | studio | Father's money | palm (row, bt+44) | frame | G P7 |
| R25 | both hands over the mouth (delight) | breaking | studio | Father's money | palm x2 over the mouth (new row) | frame | B P24 |

**painted** = Gemini has painted it (`ruby_gemini/paints_v1/`, our face put back); repaint only if the frame changed.
**new row** = the hand shape has no canon row yet: after the paint, its row goes into `docs/rules-hands-and-phones.md`
(canon repo first) with the 270 px check.

## Order

1. LIVE gag and the studio: R06, R09, R11, R13, R14, R16, R05, R08.
2. E1–E3: R04, R07, R10, R12, R15 (terrace, champagne), R18, R23.
3. Later episodes: R17, R19, R20, R21, R22, R24, R25.

## The pose lines (paste into prompt 1 of v1)

- **R01** (`ruby_R01.png`): "her right hand holds the microphone upright at her chin, fingers round the handle, the elbow down; the left hand hangs relaxed"
- **R02** (`ruby_R02.png`): "her left arm reaches out to the side at chest height holding the microphone toward the guest, fingers round the handle; the right hand at her waist"
- **R03** (`ruby_R03.png`): "her right hand holds the microphone at her chin; her left hand on her hip holds three white cue cards by their edge, the elbow out"
- **R04** (`ruby_R04.png`): "her right hand holds the microphone at her chin; her left arm out to the side, the palm open and up, presenting the guest"
- **R05** (`ruby_R05.png`): "her right hand holds the microphone at her chin; her left hand up beside her shoulder, the index finger straight up, the other fingers curled"
- **R06** (`ruby_R06.png`): "her right hand holds the microphone at her chin; her left hand up beside her face and out from it, an OK sign: thumb and index tip in a ring, three fingers up"
- **R07** (`ruby_R07.png`): "her right hand holds the microphone at her chin; her left hand at shoulder height, a thumbs-up, the fingers curled"
- **R08** (`ruby_R08.png`): "her right hand holds the microphone at her chin; her left hand on her hip, knuckles on the hip, the elbow out"
- **R09** (`ruby_R09.png`): "her left hand up beside her face and out from it, the palm open to the camera, a small wave; the right hand hangs relaxed"
- **R10** (`ruby_R10.png`): "both hands raised to shoulder height, palms open toward the camera, fingers spread; she looks down at the red wine stain on her dress"
- **R11** (`ruby_R11.png`): "her arms crossed over her waist, each hand on the other arm above the elbow, the fingers on the sleeve"
- **R12** (`ruby_R12.png`): "her left index finger at her chin, thinking; her right forearm across her waist under the left elbow"
- **R13** (`ruby_R13.png`): "her right forearm across her chest, the wrist turned up, she looks at the gold watch on it; the left hand hangs relaxed"
- **R14** (`ruby_R14.png`): "her left hand holds the red RUBY mug by its handle at her lips, she sips; the right hand hangs relaxed"
- **R15** (`ruby_R15.png`): "her right hand holds a red-wine glass by the stem in front of her chest; her left hand rests flat on the table beside her"
- **R16** (`ruby_R16.png`): "her right hand holds a gold hand mirror up by its handle at face height; her left hand holds a ruby lipstick by its gold case at her lips"
- **R17** (`ruby_R17.png`): "her right hand holds a dark phone at her ear, the elbow out; her left hand on her hip, the elbow out"
- **R18** (`ruby_R18.png`): "both hands at her chest make a heart: the fingertips touching at the top, the thumbs touching at the bottom"
- **R19** (`ruby_R19.png`): "her left index finger upright against her lips, shh; the right hand hangs relaxed"
- **R20** (`ruby_R20.png`): "her right hand holds the microphone at her chest; her left hand up toward the camera, the palm flat and open, stop"
- **R21** (`ruby_R21.png`): "her left hand just off her lips, the palm up and open toward the camera, blowing a kiss; the right hand hangs relaxed"
- **R22** (`ruby_R22.png`): "both hands hold a printed sheet in front of her chest by its upper corners, the thumbs on the front"
- **R23** (`ruby_R23.png`): "her right hand holds the microphone at her chest; her left hand covers her mouth, laughing, the fingers together"
- **R24** (`ruby_R24.png`): "her left palm flat on her own chest, the fingers together, flattered; the right hand hangs relaxed"
- **R25** (`ruby_R25.png`): "both hands over her mouth, the fingers together, delighted; the eyes wide"

Prompts 1–3 (paint, fix, cut-out): `ruby-poses-v1.md`, section "The three prompts". Attach `ruby_Rxx.png` as image 1
and `host_s2_ruby_v2_sheet.png` as image 2. Keep the watch: add to prompt 1 "keep her gold watch on her right wrist".
