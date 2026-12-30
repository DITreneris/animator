# Her Version (part 1) and Good Aim (part 2)
Ruby and Mr. Vale watch her show; the TV lies, the cut shows how it was. Part 2 is the same evening once he mutes it, to his own theme. Two loops, 1080x1920, 30 fps: 23.5 s and 20.2 s. Approved by Tomas 30 Dec 2026, with the covers I STAYED CALM. and I FORGIVE HER.
- Acting gate (M4 of `tools/motion_gate.py`): part 1 51 %, part 2 41 % (40 needed). Part 2 had 39 %; two of his unused drawings mended it (lesson 327).
- One Ruby: `face_v1.py` (nose, brown irises), `colour_v1.py` (hair and lips as in `characters/ruby_library/ruby_R09.png`), both put in where drawings are read. Her face stays about 12 % wider in "Shh" and "Is that true?".
- Covers: `covers_v1.py <out dir> [1A 1B 1C 2A 2B 2C]`; the chosen two, 1A and 2C, are in `covers/`.
- Picture: `film_v1.py <out dir> [shots...]` (drawings, 15 a second). Sound: `sound_v1.py`, `part1_sound_v1.py`, `part2_v1.py`.
- Gates: `camera_v1.py` (the frame stands), `zones_v1.py` (the app's zones), and the repo's motion and loop gates.
- `render/`: the scripts that rendered and joined the draft (they use /tmp paths of that machine).
- `gemini/`: Tomas's sheets. Rules he set here: a static frame; whole drawings, nothing stretched between them; nobody sways.
