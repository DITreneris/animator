# UptimeZ bloopers (22 Dec 2026)

Four 9:16 loops set after *The Big Bang* (E17), round Don's throne with the REVIEW TOMORROW tag. 1080×1920, 30 fps. The films (`finals/`) are not in git (`.gitignore`: `*.mp4`); Tomas has the files.

| # | Film | Length | Picture | Sound | Cover |
|---|---|---|---|---|---|
| 1 | Window ("Take it to repair") | 8.4 s | `src/blp_1b.py` | `src/blp_sfx.py`, `src/blp_music.py` | `covers/cover_blp_window_v1.png` |
| 2 | TV ("Some say. Others work.") | 11.1 s | `src/blp_1a.py` | `src/blp_sound_1a.py` | `covers/cover_blp_tv_v1.png` |
| 3 | Carousel | 8.4 s | `src/blp_2.py`, `src/blp_carousel.py`, `src/blp_take.py` | `src/blp_sound_2.py` | `covers/cover_blp_carousel_v1.png` |
| 4 | Armrest ("Is this a joke?" / "Good hands.") | 16.7 s | `src/blp_3r.py` (uses `blp_3.py`, `blp_lift.py`) | `src/blp_sound_3r.py` | `covers/cover_blp_armrest_v1.png` |

- The UPTIMEZ letters in the middle of each film: `src/blp_letters_in.py`, from `letters/`. The transition: `src/blp_sting.py`.
- Covers: `src/cover_blp.py`. The headlines VERY BUSY. / CAN'T HEAR YOU. / SPIN THE BOSS. are proposals, not yet approved by Tomas. GOOD HANDS. is a line of the film.
- Father counting money: Tomas's 16 cells, `dad_money/sheet_v1.jpg`.
- Hands: Gemini libraries of the canon (Pam D, Father A/T, the Client's FX3 fist).
- Opt-in in a shared module: `dh_props.ARMS_ON` (which armrests the throne has; the default draws as before).

**Not in git, needed for a full rebuild:** the Runway takes A, B, C (`.mp4`), the song, Tomas's letter clips and the office photo (read from `/mnt/user-data/uploads`), the unpacked frames of `UptimeZ_sting_9x16_alpha.mov` (`/tmp/t/sa`). The covers, stills and boards rebuild from git plus a DITreneris/uptimez checkout; `cover_blp.py` and `blp_3r.py` also take the three takes as arguments.

Season 2 teasers (30 Dec), which end on bloopers and use the same letters: `s2-teasers/README.md`.

Next: Sofía in the lift (postponed by Tomas, 22 Dec).
