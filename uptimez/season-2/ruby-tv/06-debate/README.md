# Ruby TV 6: *The Debate*
Ruby asks politician Mike Cain about taxes and about his bag. When he lies his hair lifts; at the bag it flies. 28.9 s, a loop, 1080x1920, 30 fps.

    python3 draft.py <work dir>                    # film.wav and draft.mp4 (the final film too, about 9 min)
    python3 draft.py <work dir> stills 0 12 20     # stills.png
    python3 covers.py <work dir>                   # covers/cover_debate_v2.png and its checks sheet

| File | What |
|---|---|
| `draft.py` | the film: times, shots, sound, the wig loop |
| `herhead.py` | takes the take's hair off Ruby and measures how her head turns, so that our own head goes on |
| `tug.py`, `sit.py`, `bag_yes.py`, `work_*.py`, `board.py` | the takes cleaned, the bag with its sticker, the work frames for Gemini, the board |
| `take/`, `gemini/`, `art/` | Tomas's takes as pictures, his Gemini pictures with prompts, the cut-outs |
| `voices.py`, `times.py`, `voices/` | the lines and their lip times |
| `the-debate-release.md` | title, description, comment |

**Rules of this film:** whoever speaks is in the picture; Ruby's face is ours in every shot; the bag stays with Cain; no party, country or flag; the lion on the bag is never seen.
