# Ruby library v2 (16 Dec)

Tomas: "stabdom generavimą, renkam geriausius kadrus ir pasidarome library". 25 poses, the best paint of each:
Gemini hands (ruby nails, the gold watch) on our Ruby in the studio, MEDIUM, 1080x1920. Board: `ruby_library_v1_board.png`.
Sources (Gemini, 941x1672, untouched): `source/gemini_Rxx.png`. Pose lines and hand-job rows: `../ruby-poses-v2.md`.

**Face:** *ours* = our face put back where Gemini kept it (ON AIR or BREAKING); *Gemini* = Gemini drew the face for the
pose (looking down, wide eyes, a kiss, behind a hand), kept because it reads and putting ours back left seams.

| ID | Pose | Face | Sharpness | Notes |
|---|---|---|---|---|
| R01 | mic at her chin | ours: ON AIR | 851 |  |
| R02 | mic held out to a guest | ours: ON AIR | 908 | Gemini added a red pendant (not our chain) |
| R03 | mic, cue cards at the hip | ours: ON AIR | 1025 |  |
| R04 | mic, presenting with an open palm | ours: ON AIR | 979 |  |
| R05 | mic, one finger up | ours: BREAKING | 922 |  |
| R06 | mic, OK sign | ours: ON AIR | 982 |  |
| R07 | mic, thumbs up | ours: ON AIR | 901 |  |
| R08 | mic, hand on the hip | ours: ON AIR | 937 | of three identical paints |
| R09 | "Good morning!" wave | ours: ON AIR | 886 |  |
| R10 | shocked palms, the wine stain | Gemini | 1044 | the suit, not the champagne dress (E3 needs the dress: a repaint later) |
| R11 | arms crossed (off air) | Gemini | 800 |  |
| R12 | a finger at her chin (Don, the odd insect) | Gemini | 905 | of two paints, the cleaner finger |
| R13 | the watch check | Gemini | 827 | looking down at the watch |
| R14 | the coffee sip | Gemini | 871 |  |
| R15s | wine glass, a hand on the table (studio) | ours: ON AIR | 856 | the studio, not the terrace (E3 terrace: a repaint later) |
| R16 | lipstick and the hand mirror (off air) | Gemini | 891 | Gemini added a red pendant |
| R17 | a call, the hand on the hip (off air) | Gemini | 897 | the phone has two camera lenses: check it reads as no brand |
| R18 | heart hands | ours: ON AIR | 928 |  |
| R19 | shh | Gemini | 849 |  |
| R20 | "no comment": stop palm | Gemini | 1010 | wide eyes, not RAGE |
| R21 | blowing a kiss | Gemini | 866 | of two paints, the hand nearer the lips |
| R22 | reading the sheet (breaking) | ours: BREAKING | 887 | the sheet carries the sunrise symbol |
| R23 | a laugh behind her hand, the mic | Gemini | 898 |  |
| R24 | the palm on her chest ("me?") | ours: ON AIR | 870 |  |
| R25 | both hands over the mouth | Gemini | 936 |  |

Sharpness: variance of the Laplacian at 640x1050; our own rig frame measures about 925. All 25 are 800-1045.

**Her colours, measured on R09 (30 Dec, RGB, medians):** hair 154, 70, 48; lips 158, 40, 74 (the upper one); skin 238, 184, 143. New Gemini sheets drift from these; `episodes/inserts/her-version/colour_v1.py` brings hair and lips back (lesson 327).

**Moving:** `runway/` - Ruby on the phone with her lipstick, one Runway take in loopable parts (24 Dec).

## Still to paint (only for E3, when it is planned)

R15 the wine on the terrace in the champagne dress, and R10 the stain on the champagne dress (work frames in
`../ruby_work_s2/`, rebuilt by `python3 src/host_s2.py s2poses`).

## Using a library pose in a shot

1. The pose's frame is the shot (studio, MEDIUM), or the hands are cut out of it by their difference to the work frame,
   with the prop they touch, and placed at the rig's hand anchor (the canon's Gemini rows of 14-15 Dec).
2. A new hand shape (OK, the wave, the stop palm, shh, the heart...) gets its row in docs/rules-hands-and-phones.md
   (canon repo first) when it first goes into a film, with the 270 px check.
