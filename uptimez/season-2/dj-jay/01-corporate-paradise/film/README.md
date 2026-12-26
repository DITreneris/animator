# DJ Jay 1: *Corporate Paradise*
**Film approved** by Tomas, 26 Dec 2026. 41.2 s, 988 frames, 1080x1920, 24 fps, a loop.

    sh build.sh          # film and cover; `film` or `cover` for one of them. About 15 minutes.

Seven source clips are not in git (repo rule: no .mp4): put them in `local/` first, see [`local/README.md`](local/README.md). Python: numpy, opencv, cairocffi, Pillow, soundfile, scipy; the font Lilita One.

| s | Shot | Line |
|---|---|---|
| 0:00 | he waters the console, the button pops, ON AIR goes out | There you go, sweetheart. |
| 0:02 | he waves | Hello, city! |
| 0:03 | the sung intro, cut on its words | DJ Jay! DJ Jay! He plays! |
| 0:08 | film countdown, the UPTIMEZ letters | Today, we're listening to UptimeZ! Corporate Paradise! |
| 0:11 | Jay | World premiere! |
| 0:13 | the clip, full screen: human vs robot | |
| 0:20 | Jay nods to the beat, the music stops | Nothing happened. |
| 0:23 | HUMAN APPROVAL REQUIRED, his close-up | A fight, with paperwork?! |
| 0:26 | the human is down | Too realistic. |
| 0:28 | the number runs up to 99.9% | Ninety nine point nine percent uptime. |
| 0:30 | Ruby TV: the letters explode | Well. There's the zero point one. |
| 0:34 | the watering cans run like a slot machine and stop at 2 | Two, out of five! |
| 0:38 | he waves; he slams the button, ON AIR comes on now that the show is over; the can comes back | Jay out! |

Times are to the nearest second or so.

- `filmas1.py` is the film: shots, sound, effects. It loads `gemini_judesys.py` (his moves from Tomas's Gemini clips: only the motion, the mouth and the room are ours), `stambus.py` (close-up), `gyvas.py` (countdown, live Jay, can roulette, intro).
- `gagai.py`, `gagas_f1.py`: the button pops, the slam, from one Runway take. `laisto.py`: then the hand, the can and the water are drawn over; only the button is left from Runway.
- `lenta.py`, `kalba*.py`, `light.py`, `gscene.py`, `v3.py`, `jay_*.py`: faces, mouths, lighting, the set, the props.
- Voice: Kokoro, am_eric 0.7 + am_michael 0.3 (`voices/balsas_f1.py`). Jingles: Runway, Eleven Music; `dj_jay_he_plays.wav` is jingle 3 with a pause instead of "you", so the boing lands alone. `JINGLE=1` puts jingle 2 at the end.
- The cover: `cover_jay_v3.py` (the picture), `v4` (Tomas's water), `v5` (the headline).
- Comments in the code are in Lithuanian.
