# Ruby TV 1: *Dr. Otto*, the smile that won't turn off
**Not approved.** Rough cut v3; Tomas, 24 Dec 2026 19:45: better lip sync and more work on the animation (v4 in progress). 20.2 s, 1080x1920, 30 fps, a loop: LIVE goes on again at 0:00.

    sh build.sh <uptimez repo> [work dir]        # -> Ruby_TV_1_Otto.mp4 (not committed)

| s | Shot | Line |
|---|---|---|
| 0.0 | Ruby's teeth flash, the lens cracks | |
| 1.1 | through the broken glass | I'm a TV star. |
| 2.4 | another camera, her palm on her chest | And I trust my dentist. |
| 4.1 | Ruby and Otto; small print *Two teeth.* | This man changed my life! |
| 6.7 | Otto masked, one brow up; the mask comes down | Is Dr. Otto right for you? / I am. |
| 9.5 | the meadow: Benny and Flora bump heads and beam on | Side effects may include smiling, |
| 11.1 | the funeral, a tooth on the coffin, TING | smiling at funerals, |
| 12.7 | the ceiling lands on Otto; the grin holds | loose ceilings, |
| 15.1 | a sweet goes in, CRACK, a tooth comes out | and free candy! |
| 17.3 | LIVE off, both hands on her mouth | |
| 18.3 | the smile springs back | It won't turn off. |

- **Voices:** Ruby Kokoro `af_sarah`, Otto `am_puck`, the fast voice `am_adam` (Tomas picked B; A, Mr. Vale, stays in `voices/` as `*_A.wav`). `voices.py`.
- **Props drawn here** (`otto_props.py`): the coffin with the tooth badge, the broken lens, the ceiling slab, its hole and halves, the loose tooth. In `film.py`: the sweet, the counter.
- **Otto's mask and thumb:** `../../../runway/reusable/otto-mask/` (Runway).
- **Captions** carry no speaker names here (outside audit, 24 Dec).
- `moves.py`: lips, lids, warps, taken over from `../../02-suzan/film/film.py`. The drawing helpers come from that folder too.
- **Heard alone, "loose ceilings" is unclear** to Whisper (the slab lands on it); with the line before it, it is understood.
