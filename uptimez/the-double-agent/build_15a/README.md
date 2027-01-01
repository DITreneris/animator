# How the 1080 files and covers of 15a were made (30 Dec 2026)

The session's scripts, as they were run, with its paths (`/tmp/aud`, `/tmp/hd_15a*`): not rebuilt from a clean checkout. They are jobs for the drawing server `../build_15b/srv2.py` (`do.sh name job.py`).

- `hd.py`, `hd1.py`, `hd2.py`: part 1 and part 2 drawn at 1080 (`src/da_hd15.py`), compared with the 540 film.
- `fin.py`, `fin2.py`: the last changes of part 2, drawn at 540 and at 1080.
- `cv.py` (with `cv.json`), `cv0.py`: the covers, `src/cover_da15_parts.py`.

`da_split.py` reads the sound of rough cut v21 from `/tmp/v21.f32`: `v21_audio_rebuild.py` makes it again from the takes.
