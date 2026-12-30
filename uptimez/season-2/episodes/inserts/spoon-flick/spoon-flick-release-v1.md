# The spoon flick (short after E07): release (28 Dec 2026)

Sofía rehearses E03's "accident" alone in the hall: she flicks coffee, plays innocent, judges herself. Father watches through the window, walks in drinking, and spills his cup on her by accident. She uses the trick on him. He grades it.

- **The film:** `Saukstelis_1080.mp4` (not in git): 1080×1920, 24 fps (12 drawings a second), 530 frames (22.1 s), BT.709, AAC 48 kHz, −15.2 LUFS, −3.7 dB peak, md5 `939b13b1f81f75c1555ee1ad87f37388`.
- **Cover:** `covers/cover_spoon_A_v1.png`, OOPS! (`cover_spoon_v1.py`; Tomas, 28 Dec 16:43; `covers/cover_spoon_ABC.png` shows the two he left).
- **Lines:** Sofía "Oops! Your dress!" · "Too fake. Again." · "I'm so sorry!" · Father "I'm so sorry." · Sofía "Oops!" · Father "Too fake. Again."
- **Checks:** `spoon_edges.py spoon_film_v4 <work dir>` PASS; speech recognition hears all six lines in the mix, 3 of 3.
- **Not done:** a person who has not seen the film.

## Build
`SOFIA_LIB3` = the canon's `library_v3`, `UPTIMEZ_CANON` = a checkout of DITreneris/uptimez, `KOKORO_DIR` = the voice models (only for new takes); the folder `/tmp/e07/mid` must exist.
1. `python3 spoon_film_v4.py <work dir> <silent.mp4>` (`SPOON_MUTE=1`: no bubbles)
2. `python3 spoon_sound_v4.py <work dir> <silent.mp4> <film.mp4>`

**Not in this repo:** Tomas's Gemini clip of Father walking in and spilling. It is in DITreneris/uptimez on `main` (`the-blueprint/rough_work/gags/library_v1/dad_spill/take.mp4`); copy it to `gemini/dad_spill/dad_spill.mp4` before building. What else can be reused: `docs/reuse-spoon-flick-v1.md` there. His 32 poses of her are in `gemini/oops_seq/`.

## What Tomas decided
- The story is built for the viewer: what is not on the screen is not in the story.
- Nobody carries coffee in a spoon; Father comes with a cup. He leaves the window by walking, not by sliding.
- One phrase at most twice: "I'm so sorry" a third time was too many. "Your jacket!" and "Your face!" rejected.
- A hand cut by the frame, or one arm pose held for eleven seconds, is a fault: `spoon_edges.py` measures both.

## Title (proposed, not confirmed)
She practiced this apology all day

## Description
An office worker rehearses the perfect "accident" with a coffee spoon. She doesn't know her boss's dad is watching.

UptimeZ Inc., an animated office comedy, season 2.
Subscribe for the next office disaster.

#UptimeZ #officecomedy #animation

## Pinned comment
Who's the better actor: her or him? ☕

## TikTok
She practiced this apology all day ☕ #UptimeZ #officecomedy #animation

## Other titles
How to fake an apology at work · The worst apology in the office
