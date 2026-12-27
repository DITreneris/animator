# Token Limit v3

Hoodyz, ME + MY AI. 1080 x 1920, 30 fps, 524 frames (17.5 s), a loop. A new story in its own files; v1 one folder up is untouched.

Hoody sits on the toilet, the tube is bare. MY AI brings a full roll and throws square after square out of the door, because none is perfect. The last perfect square is two millimetres from his finger when the limit is reached. Eva sees it all, slides a square under the door out of pity, the robot rips it back. He is left with a tiny triangle and sticks it on the bare tube: that is the scrap which falls off in frame 0.

| File | What it does |
|---|---|
| `stage.py` | Set, props and the cast on their marks. Hoody, MY AI, Eva and the faces come from the series code (`perfect-date/`, `faces_lib.py`), the hands from `assets/hands-gemini-v1/` and `gem/` |
| `frames.py` | The 19 key stills |
| `film.py` | The whole film in motion: `python3 film.py [from to]` |
| `sheet.py` | Stills of any frames on one sheet |
| `gate_wrist.py` | Fails when a hand turns more than 35 degrees off its forearm |
| `safe.py` | TikTok and Shorts dead zones on every frame: the line, the robot's visor, the scrap |
| `cover.py`, `POST.md` | Cover ("NOT NOW!") and the post text |
| `sound.py`, `finish.py` | Effects, music (119 BPM) and the one line; loudness and the mp4 |
| `voice.py` | How `my_ai_limit.wav` was made (synthetic voice) |

    python3 gate_wrist.py && python3 safe.py && python3 film.py && python3 sound.py && python3 finish.py
    ASR_DIR=... python3 ../../qa.py build/token-limit-v3-film.mp4 524 lines.json

Everything rendered lands in `build/` and is not committed.

Rules from the reviews: no long arms, no broken wrists or elbows; the shame must read (red cheeks, knees together, one hand always on the hoodie's edge); paper is soft; every joke works without sound.
