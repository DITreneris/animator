# Ruby TV captions and the app zones (reusable)
| File | What |
|---|---|
| `rtvcap.py` | `cap(im, who, "text")`: the approved caption, run from film 2's own source (cream card, red bar, Inter bold 52, foot at y 1436); `|` breaks the row. Not `tv_kit.cap` |
| `zonegate.py` | `check([(name, box), ...])`: every text box against `SAFE`, `RAIL` (`src/speech_gate.py`) and y > 720 (`CLAUDE.md` G3), read from those files; `capbox(who, text)` gives a caption's box. Tests itself on three real faults first |

One row under a close face, never over the chin; one text at a time. Example: `ruby-tv/05-alpha/film/gate.py`. Lesson 315.
