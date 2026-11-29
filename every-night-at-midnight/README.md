# Every Night at Midnight

*Prarytas valsas* ("The Swallowed Waltz"): a music-box ballerina spins, red smoke rises behind her and becomes a grinning devil, the devil swallows her mid-spin, spins in her place on the box, and turns back into her. A 6 s seamless loop for TikTok, Reels and Shorts (9:16, 1080×1920, 30 fps).

![cover](every_night_at_midnight_cover.png)

Unlike the rest of this repo, the **pictures are AI-generated frames** made by Tomas (82 PNGs, mostly 4320×7680), not drawn from code. The code here cuts, scales, re-times, relights and composites them, and synthesizes the music.

## Timeline (120 BPM, 3/4, one bar = 1.5 s)

| Time | Picture | Sound |
|---|---|---|
| 0.0 s | ballerina spins on the box, smoke rises behind her | xylophone + music box, G-minor waltz |
| 1.5 s | the devil's mouth opens | chromatic creep |
| 3.0 s | the teeth close | tritone on a bowed string (A + E♭), midnight bell on D, low boom |
| 3.0–4.0 s | the grin | descending "bones" xylophone |
| 4.0 s | the devil spins on the box | |
| 5.1 s | she unwraps from the cloak, turning back to the front | melody leads back to the first note |

## Build

```bash
# put the source frames in sources/ as valsas_<key>.png (see below), then:
./build.sh        # writes build/every_night_at_midnight_1080.mp4 and _540_x3.mp4
```

About 4 minutes. The rebuild from this folder was checked frame by frame against the delivered v19: identical pixels, identical WAV.

| Step | Script | Output (in `build/`) |
|---|---|---|
| 1 | `load.py` | `frames.npz`: frames 0001–0051 and the devil in-betweens 0018_01–07, 0019_01–07 at 1080×1920 |
| 2 | `load_start.py` | `startframes.npz`: smoke in-betweens 0001_01–05, 0002_01–07, 0003_01–05 |
| 3 | `plate2.py` | `plate.npy`: median of 13 varied frames, used for the first alpha pass |
| 4 | `cleanplate.py` | `cleanplate.npy`: frame 0001 with the dancer and smoke painted out (smooth fill + damask grain, platform rim interpolated) |
| 5 | `stage_a_frames.py` | `out11/`, `seq11.txt`: the 74 distinct pictures on the clean stage |
| 6 | `music.py` | `macabre_loop.wav` (+ `_x3`): 6 s waltz rendered over three cycles so reverb tails wrap the seam |
| 7 | `stage_b_render.py` | `out/`: 180 frames timed to the bars, spotlight grade, paper grain, dust motes; the MP4s |

`scales.json` holds the per-frame scale and anchor for the turning frames (step 5 reads it). The other modules: `comp.py`/`comp2.py` (alpha from the difference to the plate), `meas.py` (dancer height, tutu width, toe point), `place2.py` (scale about the pointe), `spin.py` (smoke layer cut from the start in-betweens), `bridge.py` (step metric; the DIS-flow morph that was tried and rejected), `frame.py`/`decor.py` (art-deco frame and Cinzel title).

## Sources (not in the repo)

The 82 source PNGs (~700 MB) stay local; `sources/` is git-ignored. Names expected:

- `valsas_0001.png` … `valsas_0051.png`: the main sequence (0046 and 0048 are not used: a ghost leg)
- `valsas_0018_01.png` … `_07`, `valsas_0019_01.png` … `_07`: the devil's in-betweens
- `valsas_0001_01.png` … `_05`, `valsas_0002_01.png` … `_07`, `valsas_0003_01.png` … `_05`: the rising-smoke in-betweens (only their smoke is used)

## How the loop is put together

- **The spin is one continuous turn, one direction.** The return (0035–0045: back → profile → front) plus the same frames mirrored and reversed (front → other profile → back) make a full revolution. Before the swallow she turns front → left → back → right while the smoke rises; after the devil she comes out of the cloak turning back to the front, which is where the loop starts.
- **Size is matched by height and tutu width together** (geometric mean, smoothed over neighbours), anchored at the pointe on the box. Height alone left her visibly bigger in the return frames, which are drawn with a wider tutu.
- **Ramps instead of jumps:** the devil's cloak shrinks to the ballerina's size over six frames (0029–0034); the spin grows 11 % over 1.2 s to meet the swallow frames.
- **Smoke** is cut from the 17 start in-betweens (colour mask, minus the old standing dancer) and laid behind the spinning dancer; it fades in over the first three frames of the loop.
- **Look:** spotlight grade (beam on the dancer and a second pool on the box, edges down to 50 %), muted gold title, static paper grain plus ffmpeg temporal noise, 70 dust motes whose paths repeat exactly every 6 s.

## Status

v19 delivered 29 Nov: 6.0 s, picture and music on the same bars, seam step 6.3 against a median of 4.7. Known: the biggest steps are where the mouth appears (10.7), inside the swallow (0009 → 0010) and the cloak dropping (0033 → 0034); each needs one generated in-between. She does not turn during the swallow itself (about 1 s), because those frames have her and the devil in one drawing. The waltz is original, in the manner of Saint-Saëns' *Danse macabre*; a public-domain recording of the real piece can replace it.

Lessons: [`docs/lessons.md`](../docs/lessons.md) §252.
