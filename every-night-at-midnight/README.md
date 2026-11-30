# Every Night at Midnight

*Prarytas valsas* ("The Swallowed Waltz"): a music-box ballerina spins, red smoke rises behind her and becomes a grinning devil, the devil swallows her mid-spin, spins in her place on the box, and turns back into her. A 7.5 s seamless loop (five bars of 3/4 at 120 BPM) for TikTok, Reels and Shorts (9:16, 1080×1920, 30 fps).

![cover](every_night_at_midnight_cover.png)

Unlike the rest of this repo, the **pictures are AI-generated frames** made by Tomas (82 PNGs, mostly 4320×7680), not drawn from code. The code here cuts, scales, re-times, relights and composites them, and synthesizes the music.

## Timeline (120 BPM, 3/4, one bar = 1.5 s, five bars)

| Time | Picture | Sound |
|---|---|---|
| 0.0 s | ballerina spins on the box (one direction, full turn) | xylophone + music box, G-minor waltz |
| 0.1–2.3 s | the devil's silhouette rises from her feet behind her, darkening | the theme climbs (bar 2), chromatic creep (bar 3) |
| 2.3–2.5 s | horns grow, the mouth opens | |
| 2.5–4.5 s | the swallow: arms, head under the teeth, tutu, legs | |
| 4.5 s | the teeth close, a short red flash | tritone on a bowed string (A + E♭), midnight bell on D, low boom |
| 4.5–5.5 s | the grin | descending "bones" xylophone |
| 5.5 s | the devil spins on the box | |
| 6.4–6.7 s | the cloak slides to her hips and dissolves; she turns back to the front | melody leads back to the first note |

The spotlight swells softly on every downbeat.

## Build

```bash
# put the source frames in sources/ as valsas_<key>.png (see below), then:
./build.sh        # writes build/every_night_at_midnight_1080.mp4 (7.5 s) and _540_x3.mp4
```

About 5 minutes. The rebuild from this folder was checked frame by frame against the delivered v24: identical pixels, identical WAV.

| Step | Script | Output (in `build/`) |
|---|---|---|
| 1 | `load.py` | `frames.npz`: frames 0001–0051 and the devil in-betweens 0018_01–07, 0019_01–07 at 1080×1920 |
| 2 | `load_start.py` | `startframes.npz`: smoke in-betweens 0001_01–05, 0002_01–07, 0003_01–05 |
| 3 | `plate2.py` | `plate.npy`: median of 13 varied frames, used for the first alpha pass |
| 4 | `cleanplate.py` | `cleanplate.npy`: frame 0001 with the dancer and smoke painted out (smooth fill + damask grain, platform rim interpolated) |
| 5 | `stage_a_frames.py` | `out11/`, `seq11.txt`: the 74 distinct pictures on the clean stage |
| 6 | `new_frames.py` | `newframes.npz`: the six frames generated on 29 Nov, registered and placed on the clean stage |
| 7 | `music.py` | `macabre_loop.wav` (+ `_x3`): 7.5 s waltz rendered over three cycles so reverb tails wrap the seam |
| 8 | `stage_b_render.py` | `out/`: 225 frames timed to the bars; the devil silhouette growing behind the spin; two optical-flow bridges (horns growing, cloak dissolving); spotlight grade with a downbeat swell and the bite flash; paper grain; dust motes; the MP4s |

| 9 | `social_cut.py` | `every_night_at_midnight_social_1080.mp4` (7.5 s, for TikTok / Reels / Shorts, which loop it themselves), `_social_1080_x3.mp4` (22.5 s, three seamless cycles, for places that do not loop) and `_540_x3` (review): the posted cut, started one bar in (1.5 s); `every_night_at_midnight_cover.png` (3.0 s) |

**The posted cut starts at 1.5 s.** Picture and music are rotated by the same bar, so the seam does not move and the music still starts on a downbeat. The first frame already has the devil's shadow behind her, the mouth opens at 1.0 s and the teeth close at 3.0 s: inside the first three seconds that the platforms measure. The cover is her reaching up into the open mouth.

`scales.json` holds the per-frame scale and anchor for the turning frames (step 5 reads it). The other modules: `comp.py`/`comp2.py` (alpha from the difference to the plate), `meas.py` (dancer height, tutu width, toe point), `place2.py` (scale about the pointe), `spin.py` (smoke layer cut from the start in-betweens), `bridge.py` (step metric and the DIS-flow morph, used only between two drawings of the same pose), `segw.py` (window crop and dancer cut-out for generated frames), `frame.py`/`decor.py` (art-deco frame and Cinzel title).

## Sources (not in the repo)

The 88 source PNGs (~720 MB) stay local; `sources/` is git-ignored. Names expected:

- `valsas_0001.png` … `valsas_0051.png`: the main sequence (0046 and 0048 are not used: a ghost leg)
- `valsas_0018_01.png` … `_07`, `valsas_0019_01.png` … `_07`: the devil's in-betweens
- `valsas_0001_01.png` … `_05`, `valsas_0002_01.png` … `_07`, `valsas_0003_01.png` … `_05`: the rising-smoke in-betweens (no longer shown; the build still reads them)
- `valsas_0004a.png` (the devil as a dark dome), `valsas_0004b.png` (horn stubs): made by inpainting on 0004
- `valsas_0009a.png` … `c`: her head going under the teeth, made on 0010
- `valsas_0034a.png`: the cloak slid to her hips, made on 0034

## How the loop is put together

- **The spin is one continuous turn, one direction.** The return (0035–0045: back → profile → front) plus the same frames mirrored and reversed (front → other profile → back) make a full revolution. Before the swallow she turns front → left → back → right while the smoke rises; after the devil she comes out of the cloak turning back to the front, which is where the loop starts.
- **Size is matched by height and tutu width together** (geometric mean, smoothed over neighbours), anchored at the pointe on the box. Height alone left her visibly bigger in the return frames, which are drawn with a wider tutu.
- **Ramps instead of jumps:** the devil's cloak shrinks to the ballerina's size over six frames (0029–0034); the spin grows 11 % over 1.2 s to meet the swallow frames.
- **The devil grows behind the spin.** The dome from `0004a` is cut out and laid behind the turning dancer, scaled up from her feet and darkened over 2.2 s, then replaced by the horn stubs from `0004b`. The patchy smoke from the start in-betweens read as a stain to cold viewers and is no longer shown.
- **Credit line:** `PROMPTANATOMY.APP` under the title, Cinzel 28 in a dimmer gold. It sits in the top band because TikTok and Reels cover roughly the bottom 400 px with the caption and the right edge with buttons.
- **Look:** spotlight grade (beam on the dancer and a second pool on the box, edges down to 50 %), muted gold title, static paper grain plus ffmpeg temporal noise, 70 dust motes whose paths repeat exactly every 6 s.

## Status

v26 (final) delivered 29 Nov: 7.5 s, picture and music on the same bars, seam step 6.4 against a median of 4.6. Encoded for posting: H.264 High, BT.709 tagged (limited range), CRF 16 capped at 14 Mbit/s, light temporal grain; audio about −14.5 LUFS with the peak below −1 dBFS. The grin frames (0017–0019 and their in-betweens, from smaller sources) get an unsharp mask. Known: three steps above 10 remain where a pose changes (the mouth opening, her head going under the teeth, the cloak dropping from her shoulders); the flash at the bite adds two more on purpose. She does not turn during the swallow itself. Not yet shown to people with sound on. `NOM2=1` builds the variant without the dissolving-cloak bridge frame. The waltz is original, in the manner of Saint-Saëns' *Danse macabre*.

Lessons: [`docs/lessons.md`](../docs/lessons.md) §252.
