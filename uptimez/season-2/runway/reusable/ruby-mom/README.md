# Ruby and Mom: gags, bloopers, cut-outs
Tomas's 18 Gemini takes of Ruby interviewing Mom in the Ruby TV studio, cut out over an empty studio (26 Dec 2026). His call: the bloopers do not loop; they are for variety now and whenever Ruby invites Mom again, so take from here instead of redrawing. No words, no bubbles.

| Gag | Length | Starts → ends | Takes |
|---|---|---|---|
| `mikrofonas`: Mom grabs the microphone, three pulls, Ruby yanks it away | 5.5 s | calm 4 → calm 4 | 4, 3, 2, 8 |
| `buciniai`: a heart blown there and back | 5.2 s | 4 → 4 | 4, 12, 11, 10, 9 |
| `rankos`: the handshake | 3.7 s | 4 → 4 | 4, 18, 17 |
| `isejimas`: Mom storms off, the armchair stays empty | 6.7 s | 4 → empty armchair | 4, 6, 7, 15, 16, Ruby 8 |
| `bloopers`: microphone, kisses, exit, with TAKE cards | 15.9 s | not a loop | |

`python3 gags.py all`, `python3 gags.py bloopers`; still frames: `python3 gags.py stills isejimas 3.8 5.7`. The mp4 go to `out/` and stay out of git. Needs numpy, opencv, scipy, soundfile, pycairo, ffmpeg and the font Lilita One.

- `cutouts/NN_ruby.webp`, `NN_mom.webp`: every take on clear ground, 1512x2688, laid on `studio_empty.png` with no offset. 03, 17 and 18 are `both`: they hold the microphone or hands.
- `sheet.jpg`: the takes by number (5, 13 and 14 are near copies of 4).
- `studio_empty.png`: both armchairs empty. The insides of the chairs and part of the skyline are drawn in code, no take shows them.
- A new gag is a list of (time, take, direction, size) for `acting()`.
- `source/`: how the studio and the cut-outs were made. Needs the 18 takes as `set/NN.png`; they are not in git.

Watch: the angry Mom (1-3, 6-8, 15, 16) has a rounder head than the calm one. The gags were not shown to cold viewers.
