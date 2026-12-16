# Ruby library v1 (16 Dec)

Tomas: "stabdom generavimą, renkam geriausius kadrus ir pasidarome library". Sixteen poses, the best paint of each,
Gemini hands (ruby nails, the gold watch) on our Ruby in the studio, MEDIUM, 1080x1920. Board: `ruby_library_v1_board.png`.
Sources (Gemini, 941x1672, untouched): `source/gemini_Rxx.png`. Pose lines and hand-job rows: `../ruby-poses-v2.md`.

**Face:** *ours* = our face put back where Gemini kept it (ON AIR or BREAKING); *Gemini* = Gemini drew the face for the
pose (looking down, wide eyes, behind a hand), kept because it reads and putting ours back left seams.

| ID | Pose | Face | Sharpness | Notes |
|---|---|---|---|---|
| R01 | mic at her chin | ours: ON AIR | 851 |  |
| R02 | mic held out to a guest | ours: ON AIR | 908 | Gemini added a red pendant (not our chain) |
| R03 | mic, cue cards at the hip | ours: ON AIR | 1025 |  |
| R05 | mic, one finger up | ours: BREAKING | 922 |  |
| R09 | "Good morning!" wave | ours: ON AIR | 886 |  |
| R10 | shocked palms, the wine stain | Gemini | 1044 | the suit, not the champagne dress (E3 needs the dress: a repaint later) |
| R11 | arms crossed (off air) | Gemini | 800 |  |
| R13 | the watch check | Gemini | 827 | looking down at the watch |
| R15s | wine glass, a hand on the table (studio) | ours: ON AIR | 915 | the studio, not the terrace (E3 terrace: a repaint later) |
| R16 | lipstick and the hand mirror (off air) | Gemini | 891 | Gemini added a red pendant |
| R17 | a call, the hand on the hip (off air) | Gemini | 897 | the phone has two camera lenses: check it reads as no brand |
| R19 | shh | Gemini | 849 |  |
| R20 | "no comment": stop palm | Gemini | 1010 | wide eyes, not RAGE |
| R23 | a laugh behind her hand, the mic | Gemini | 898 |  |
| R24 | the palm on her chest ("me?") | ours: ON AIR | 870 |  |
| R25 | both hands over the mouth | Gemini | 936 |  |

Sharpness: variance of the Laplacian at 640x1050; our own rig frame measures about 925. All sixteen are 800-1045.

## Not in the library yet (generation stopped on purpose)

R04 presenting palm, R06 OK sign, R07 thumbs up, R08 mic + hand on hip, R12 finger at the chin, R14 the coffee sip,
R15 wine on the terrace in the champagne dress, R18 heart hands, R21 blowing a kiss, R22 the breaking sheet.
Their work frames are ready (`../ruby_work_s2/`); paint one when an episode needs it, on its own frame, full size.

## Using a library pose in a shot

1. The pose's frame is the shot (studio, MEDIUM), or the hands are cut out of it by their difference to the work frame,
   with the prop they touch, and placed at the rig's hand anchor (the canon's Gemini rows of 14-15 Dec).
2. A new hand shape (OK, the wave, the stop palm, shh, the heart...) gets its row in docs/rules-hands-and-phones.md
   (canon repo first) when it first goes into a film, with the 270 px check.
