# v7 layers: the reaction close-up, pose to pose

Gemini drew three keys of the close-up where Hoody draws the heart (sources `src_gemini_*`):

| Key | Used (reaction local frame) | Pose |
|---|---|---|
| K2 | < 330 (first close-up) | pencil on the pad, starting |
| K1 | 330-379 (second close-up) | pencil at the heart's bottom, left half drawn |
| K3 | 380+ (before his OH) | heart done, pencil lifted |

Build: `reg.py` registers K2 and K3 to K1 by the face, `padfit.py` fits their pad to K1's pad (`src_k*_fitted.png`),
`make_plate.py` cuts each key into `plate_<k>.png` (torso, arms, hands and pad as one piece, Gemini's red line
painted out, soft outer edge) and `hand_<k>.png` (the writing hand and pencil again, matted against the pad).
`other.h` draws the plate pinned to the desk, the film's heart line on its pad, then the hand. Nothing tracks the
pencil: a single drawn hand cannot follow the line without showing the sleeve's cut edge (tried 21 Dec, failed 3 times).
