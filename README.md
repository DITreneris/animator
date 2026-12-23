# animator

Code-generated vertical videos (9:16, 1080×1920) for TikTok, Reels and Shorts: memes about AI and vibe coding, turned into short animated loops. By [promptanatomy.app](https://promptanatomy.app).

Every frame is drawn from code, so a video can be rebuilt exactly from this repo with no stock footage or AI video generators. Sound is code-built or assembled from kept takes depending on the series; Hoodyz uses Tomas's recordings, Flite guide takes and Kokoro placeholders as well as synthesized effects.

## Videos

| Folder | Video | Length | Status |
|---|---|---|---|
| [`payday-slam/`](payday-slam/) | **Payday Slam**: who gets paid? Employee, Freelancer, Founder… and the vibe coder who pays to work | 17 s | ✅ Source + render |
| [`payday-slot-machine/`](payday-slot-machine/) | **Payday Slot Machine**: each career's slot machine spins out its monthly pay, ending on "One prompt away from revenue." | 19 s | ✅ Source + render |
| [`the-list/`](the-list/) | **The List**: the same joke on one screen, doodle style, with recorded voices | 17 s | ✅ Source + render |
| [`uptimez/`](uptimez/) | **UptimeZ Inc.** (formerly Uptime Inc.): AI office sitcom. A start-up whose search product finds nothing, its CEO Don who can sell anything, Sofía, Pam, an HR robot that is always technically right, Mom, the Client and Father. Season 1 Acts A–D: *Day One* to *One Star* (ep. 11 master), *Daddy's Home* (ep. 12), *The Offer* (ep. 13) and *Pick a Side* (ep. 14 board), plus *Office Noir* 1–4 and the prequel shorts. Start with [`uptimez/INDEX.md`](uptimez/INDEX.md) and the series bible [`uptimez/STORYLINE.md`](uptimez/STORYLINE.md) | 15–97 s | ✅ Source + renders |
| [`choose-career/`](choose-career/) | **Choose Your Career**: sound effects added to the four-panel pay GIF, plus a 9:16 cut | 10 s | ✅ Source + render |
| [`hoodyz/`](hoodyz/) | **ME + MY AI** (Hoodyz): Hoody, his robot MY AI, Eva, the cat and HARV. The active index is [`hoodyz/README.md`](hoodyz/README.md), covering shipped films, roughs, source-only packages and frozen experiments. | 7–28.5 s | ✅ Source + renders |
| [`chat-gifs/`](chat-gifs/) | **Emma Blocked**, **Babe / Voice Agent** and **Claude / Backups**: chat GIFs re-timed, reframed to 9:16 and given synthesized sound | 12–15 s | ✅ Source + render |
| [`the-nine-laws/`](the-nine-laws/) | **The Nine Laws** (SeaShell, the hermit-crab Super AI): *The Nine Laws*, Part 2 *Almost Done*, Part 3 *The Bug Trains You* (a David Lynch *Rabbits*-style score). Synthesized soundtracks on supplied video | 21–45 s | 🔊 Sound source + render (picture and voice clips not in repo) |
| [`every-night-at-midnight/`](every-night-at-midnight/) | **Every Night at Midnight** (*Prarytas valsas*): a music-box ballerina spins, the devil swallows her mid-spin and turns back into her. Seamless loop from AI-generated frames, synthesized *Danse macabre*-style waltz | 7.5 s | ✅ Source + build (source frames local) |
| [DITreneris/incrediblez](https://github.com/DITreneris/incrediblez) | **Incredible Toolz**: Breathe, Echo Chamber, The Heart That Operates Itself, Pain, Blackout, Full Disclosure, Self-Made Man, Lullaby, Snooze, Sweet Tooth, Tiger & Dragon, Walk (plan only), Last One. | 6–7.5 s | Moved to its own repo |

The full history of the work, including concepts not yet built, is in [`docs/sessions.md`](docs/sessions.md). Craft lessons and consolidated production rules live in [`docs/lessons.md`](docs/lessons.md) and [`docs/rules-hands-and-phones.md`](docs/rules-hands-and-phones.md).

Analysis write-ups, analytics exports, generated `stage5_pack/` carousels, new `.mp4` renders, intermediate contact-sheet PNGs (`board`, `layout`, `storyboard`, `cold_test*`) and keys stay on this machine (`.gitignore`; already-tracked files stay tracked). Film source code, kept voice takes, scripts, timing, final covers and lessons stay in the repo.

## Quick start

Needs Python 3.10+, ffmpeg and a few Python packages:

```bash
pip install -r requirements.txt
./payday-slam/build.sh          # writes payday-slam/Payday_Slam.mp4
```

Check single frames before a full render:

```bash
python3 payday-slam/render.py check 0 228 420   # writes payday-slam/check/f000.jpg …
```

## Canvas-drawn doodle episode

`the-list/` is drawn on an HTML canvas in headless Chromium (Playwright) instead of Pillow or cairo, at 12 poses per second. Build it with `./the-list/build.sh`; it needs Node with `playwright` as well as the Python packages.

## Cairo-drawn episodes

`uptimez/` uses its own paper-cutout kit and a single `build.sh` for all its episodes; see [`uptimez/README.md`](uptimez/README.md).

The older Hoodyz episodes (`hoodyz/says-here-boss/`, `hoodyz/thank-you/`, `hoodyz/make-it-better/` and `hoodyz/just-for-now/`) share one cartoon style (the hoodie guy, white robots, the rewind effect) drawn with pycairo instead of Pillow. `hoodyz/gave-my-ai-my-phone-at-2-am/v6/` is the C++ cairo exception (`episode.cpp`, `render.sh`) and keeps its own fonts. Each Python version folder usually has:

- `v.py`: the character and prop library as it stood for that version
- `render.py`: the scenes (`python3 render.py frames 0 120` for check frames, `render` for all scenes)
- `audio.py`: synthesized music and effects, mixed with the voice lines in `vo/`
- `voices.py`: optional, regenerates raw voice takes with Kokoro
- `build.sh`: full render and mux

## How a video is built

1. **`plan.json`**: frame-accurate timing for every beat (30 fps), so visuals and sounds share one clock.
2. **`render.py`**: draws each frame with Pillow, then pipes the scenes to ffmpeg (H.264, BT.709, yuv420p).
3. **`audio.py`**: synthesizes the music and sound effects with NumPy/SciPy, cued to the same frame numbers.
4. **`build.sh`**: renders the scenes in parallel, normalizes the audio to about −14 LUFS and muxes the final MP4.

## Fonts and licensing

- `fonts/LilitaOne-Regular.ttf` is the Lilita One typeface, © Google Inc. / the Lilita One authors, under the SIL Open Font License 1.1 (`fonts/LilitaOne-OFL.txt`). Used by the cairo-drawn episodes.
- The episodes with spoken lines use voices made with Kokoro-82M v1.0 (`kokoro-onnx`). The weights are Apache-2.0 ([`docs/licenses/kokoro.md`](docs/licenses/kokoro.md), decided 28 Nov 2026). The model files stay out of git. The films stay all rights reserved.

- `fonts/PermanentMarker-Regular.ttf` is the Permanent Marker typeface, © 2010 Font Diner, Inc., under the Apache License 2.0 (`fonts/PermanentMarker-LICENSE.txt`). Used by *The List*.
- `fonts/Anton-Regular.ttf` is the Anton typeface, © The Anton Project Authors, under the SIL Open Font License 1.1 (`fonts/Anton-OFL.txt`).
- `fonts/Inter-400.ttf`, `Inter-700.ttf`, `Inter-800.ttf` are the Inter typeface, © The Inter Project Authors, under the SIL Open Font License 1.1 (`fonts/Inter-OFL.txt`). Used by *UptimeZ Inc.* post cards and character sheets.
- `fonts/ArchivoBlack-Regular.ttf` is the Archivo Black typeface, © 2017 The Archivo Black Project Authors, under the SIL Open Font License 1.1 (`fonts/ArchivoBlack-OFL.txt`). Used by *Payday Slot Machine*.
- `fonts/Cinzel.ttf` is the Cinzel typeface, © 2020 The Cinzel Project Authors, under the SIL Open Font License 1.1 (`fonts/Cinzel-OFL.txt`). Used by *Every Night at Midnight*. The Incrediblez copy lives in [DITreneris/incrediblez](https://github.com/DITreneris/incrediblez) `fonts/`.
- No license has been chosen yet for the code and videos, so all rights are reserved by default.
