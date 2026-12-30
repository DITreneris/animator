# UptimeZ season 2: four teasers (30 Dec 2026)

Trailer cuts from Tomas's finished 1080 films. Nothing is redrawn. Each one ends on the neon title, the TV goes off, a blooper plays, the TV comes on and the film loops. 1080×1920, 30 fps, 120 BPM. Tomas approved the films at 12:56 and covers v2 at 13:26. The films are not in git (`*.mp4`); he has them in `UptimeZ_S2_anonsai.zip`.

| # | Teaser | Length | Blooper | Script | Cover |
|---|---|---|---|---|---|
| 1 | Our CEO Died | 17.4 s | "Again." (Good Aim) | `src/teaser_1.py` | `covers/cover_teaser_1_our_ceo_died_v2.png` |
| 2 | Stay Calm | 16.0 s | "Too fake. Again." (the spoon film) | `src/teasers_2_4.py 2` | `covers/cover_teaser_2_stay_calm_v2.png` |
| 3 | Whose Bag | 19.6 s | the tug of the bag (The Debate) | `src/teasers_2_4.py 3` | `covers/cover_teaser_3_whose_bag_v2.png` |
| 4 | Her Version | 22.0 s | OFF AIR (Hero Saves Two) | `src/teasers_2_4.py 4` | `covers/cover_teaser_4_her_version_v2.png` |

Proposed order: 2, 3, 4, then 1 on the day of E01, because 1 shows that the boss is alive. Texts for YouTube and TikTok: `s2-teasers-release-v1.md`.

## Rebuild

Work in an empty folder; the output lands there.

```
export UZ_FILMS=<folder with the finished 1080 films>
export UZ_RUBY_GREEN=<clip 0fe90b87 as 001.png, 002.png ...>
python3 <here>/src/teaser_1.py          # d1.mp4
python3 <here>/src/teasers_2_4.py 2     # d2.mp4; run 3 and 4 one at a time (memory)
python3 <here>/src/covers.py            # A1-A4.png, needs only git
```

- The films are found by the start of their names (`src/paths.py`).
- The voices are the films' own dry takes from `season-2/` (`src/lines.json` says where each one sits). The old sound of the films is not used. Four new takes for teaser 1 are in `vo/` (af_sarah).
- The theme: `season-2/music-bank/teaser/uptimez-s2-teaser-theme.mp3` (Runway).
- For the next teaser take the reusable parts from the canon repo: DITreneris/uptimez `docs/reuse-s2-teasers-v1.md`.
- The letters: `../letters/word_h.png` in the neon of `uptimez/payday/src/raides.py`, laid by `src/neon.py`.
- Rebuilt from this folder on 30 Dec against the approved files: the covers are pixel for pixel the same, the sound is the same, the picture differs only at the level of compression (at least 56 dB in every frame).

## Checks and known faults

`gate/` holds the cuts and the voice boxes for `tools/motion_gate.py` and `tools/animation_check.py`. The loop gate passes on all four; loudness is about -15 LUFS, peak at most -1.2 dB. Two cold viewers without sound told all four stories (before the last fixes; not repeated).

Open, known to Tomas:
- M4 (acting) fails on short dialogue shots and on teaser 1 as a whole (35 %, 40 needed).
- M3 (lips) fails on five lines: "Again.", "Three tips...", "Too fake. Again.", Cain's "No.", the Client's "No!".
- Teaser 4: the edge of the "She attacked me!" card is under the app's buttons.
- The sound was measured, not listened to.
- Teaser 1 says COMING SOON; if it goes out with E01, OUT NOW is the open question.
