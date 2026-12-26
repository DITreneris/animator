# Ruby TV 1: *Dr. Otto*, the smile that won't turn off
**Film approved** by Tomas, 25 Dec 2026. Cover A, *HELP.* (`../covers/cover_otto_A_v2.png`, `cover_otto.py`); TRUST ME. with the ceiling was turned down: it does not fit the story. 23.9 s, 1080x1920, 30 fps, a loop: LIVE goes on again at 0:00.

    sh build.sh <uptimez repo> [work dir]        # -> Ruby_TV_1_Otto.mp4 (not committed)

| s | Shot | Line |
|---|---|---|
| 0.0 | Ruby's teeth flash, the lens cracks | |
| 1.1 | through the broken glass | I smile for a living. |
| 2.6 | another camera, her palm on her chest | So I trust Dr. Otto. |
| 4.3 | Ruby and Otto, the hero shot; the smile sparkles (no small print: Tomas, 25 Dec) | This man changed my life! |
| 6.9 | Otto masked, one brow up; the mask comes down | Is Dr. Otto right for you? (Ruby) / I am. |
| 9.7 | the ad burst, cut on the words: he waves, brushes, hands up, the BOOK NOW card | The new Otto Smile! Clean! Cheap! Book now! |
| 12.7 | Benny's passport photo: the smile won't go | Side effects may include smiling, |
| 14.7 | the funeral, a tooth on the coffin, TING | smiling at funerals, |
| 16.3 | the ceiling lands on Otto on "loss"; the grin holds | ceiling loss, |
| 18.7 | a free sweet goes in, CRACK, a tooth comes out | and coming back. |
| 20.9 | LIVE off, both hands on her mouth | |
| 21.8 | the smile springs back | It won't turn off. |
| 23.4 | LIVE on again: she sees the lamp, blinks, and is frame 0's smile | |

- **The loop:** `smile_(t)` draws the opening and, with t < 0, the last frames, so the seam is one step like any other; the music comes back with the lamp on the theme's own tail.
- **The ad voice** gets five frames of silence after "Clean!" and "Cheap!" (`breaths`); the pictures' cuts are `CUTS` in `ad_shots.py`.
- **App buttons:** Benny (funeral) and Otto (candy) stand `RAIL` = 60 px left of where they were drawn first.
- **Lips:** `times.py` reads each sound's length from Kokoro itself (`voices/times.json`); `lips.py` draws 12 mouth shapes from it. Run `times.py` again after any new line.
- **Ad burst:** `ad_shots.py`; **Benny's photo:** `passport.py`; their pictures (Tomas, Gemini) are in `ad/`.
- **Voices:** Ruby Kokoro `af_sarah`, Otto `am_puck`, the fast voice `am_adam` (Tomas picked B; A, Mr. Vale, stays in `voices/` as `*_A.wav`). `voices.py`.
- **Props drawn here** (`otto_props.py`): the coffin with the tooth badge, the broken lens, the ceiling slab, its hole and halves, the loose tooth. In `film.py`: the sweet, the counter.
- **Otto's mask and thumb:** `../../../runway/reusable/otto-mask/` (Runway).
- **Captions** carry no speaker names here (outside audit, 24 Dec).
- `moves.py`: lips, lids, warps, taken over from `../../02-suzan/film/film.py`. The drawing helpers come from that folder too.
- **Heard alone, "Otto Smile" can be taken for "auto smile"** (Whisper); the big title on screen says it.
