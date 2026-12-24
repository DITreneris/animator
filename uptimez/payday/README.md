# PAYDAY with the UptimeZ cast (23 Dec 2026)

A remake of the Hoodyz film [`../../hoodyz/payday-deadpan-e`](../../hoodyz/payday-deadpan-e): Don cranks money out of a press in the basement, the robot takes it up, the Client signs without reading, Father fills his bag while the TV says Don is DECEASED. Don gets a #1 EMPLOYEE portrait with a mourning ribbon, and the press eats it. A seamless loop, 29.83 s, 895 frames, 1080×1920, 30 fps, with sound. Status: v5, built from his notes, waiting for Tomas's word.

| Version | What the viewer sees | Sound | Build |
|---|---|---|---|
| A | the whole building in one still frame | the last chorus of *Corporate Paradise* and a few key effects | `./build.sh A` |
| B | one walking camera, then the whole house from Sofía's ride on | effects, the song's four robot lines, "Uptime Z" at the portrait | `./build.sh B` |

Both are the same film function, `film.film(t, scale)`; only the camera differs.

## Build

Needs a DITreneris/uptimez checkout next to this repo (or `UPTIMEZ_CANON`), the song (`PAYDAY_SONG`) and, for the stems, the UVR-MDX-NET-Voc_FT model (`UVR_MODEL`). Python: pycairo, opencv, numpy, scipy, librosa, soundfile, Pillow, sherpa-onnx; ffmpeg with rubberband.

```
./build.sh stems     # the voices out of the song, once
./build.sh A         # about 5 minutes on two cores
./build.sh B
```

Everything lands in `out/` (ignored). **Not in git:** the finished films (Tomas has them), the song, the stems.

## Files (`src/`)

| File | What |
|---|---|
| `film.py` | the time table, both cameras, the whole film |
| `motion_test3.py` | the basement: the crank, the jam, the break |
| `press.py` … `press4.py` | the press and Don at it |
| `floors.py` … `floors4.py` | the Client, Father, Sofía, the TV, the clunk that climbs the house |
| `loaders.py` | the boxes, the shredder, the pipe |
| `raides.py` | the UPTIMEZ neon in the lift shaft (Tomas's letters from `../bloopers/letters`) |
| `world.py`, `shots.py`, `rigs.py` | the set, the lift, the rigs |
| `gem_cut.py`, `gems.py` | hands and figures cut from the canon's Gemini libraries |
| `garsas.py`, `muzika.py`, `sep.py` | effects and mix, the song, the stems |
| `cover_payday.py` | the covers |
| `chk.py` | frame count, the seam, single-frame jumps |

`art/rankos_1.jpg` is Tomas's Gemini sheet of the loading hands. The effects are synthesised; the one recording is Sofía's "Ew." from S2 E01.

## Decided by Tomas

- Don cranks, the Client is CEO, Father the investor. Two versions.
- Sofía works on II, rides down, says "Ew.", goes back by the stairs; from her ride on, B stays wide so that is seen.
- **No frozen frames and no hush before a blow.** A 0.4 s dead stop before the break read as a bug, twice.
- The clunk climbs the three floors as one wave, with no shake of the whole frame.
- The neon: the break blows it out from Z up to U; on the way down it lights letter by letter and burns over the seam.

## Covers (picked by Tomas, 23 Dec)

- A: `covers/cover_payday_teamwork.png`, **TEAMWORK.**
- B: `covers/cover_payday_working.png`, **STILL WORKING.**

`python3 src/cover_payday.py teamwork working` (needs `fonts/LilitaOne-Regular.ttf` installed). The script also holds an unused spare, `ew`.

## Payday POV: Sofía in the lift (24 Dec, `./build_pov.sh`)

A separate 16.7 s loop from the same floors, seen through the eyes of whoever is in the lift. An insert outside the season's canon, like the bloopers.

Dad is caught counting, the doors snap shut, he is drinking coffee (a banknote for a tea bag); a manicure at the button; the Client's lamp goes out at the sight of us; Don lets go of the wheel, presses the call button, and the doors open on Sofía on the throne: "Going up."

| File | What |
|---|---|
| `pov_board.py` | the cabin, doors, light, the button close-up, the throne; the zones (`SHIFT`, `UP`, `CLX`) |
| `pov_film.py` | the time table and every shot |
| `pov_sound.py` | the lift's speaker, the drop on her doors, the effects |
| `cover_pov.py` | the cover, `covers/cover_payday_pov_up.png`, **GOING UP.** (spares in code: `busy`, `coffee`) |
| `art/nagai/` | Tomas's Gemini paints of her hand; the film uses `ranka_v3.jpg`, the nail colours are laid over it |
| `pov_release.md` | YouTube title, description, pinned comment |
| `voice/going_up_sofia.wav` | her line, take B (`af_bella`, speed 0.8) |

Decided by Tomas: the three see the camera and stop; no thumbs-up at the end, she just sits like a queen; line B; cover A. Not in git: the mp4 and the song. Her seated sheet and faces come from the uptimez branch `sofia-s2-hands-looks` (not merged there yet).
Story props sit in x 40-930, y 220-1480 of 1080x1920 (TikTok and Shorts).

## Open

A listen on a phone: the choir's "Uptime Z" at 18 s in A, "Uptime" at 17 s in B.
