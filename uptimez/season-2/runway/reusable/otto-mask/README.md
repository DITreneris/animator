# Dr. Otto pulls his mask down, thumb up (reusable)
Runway Seedance 2.6, task 16515fd7-4d93-48b0-97ad-796f5613a127, 4 s, 1080x1920, 24 fps, 160 credits (24 Dec 2026). First and last frame from his own library cells (`make_frames.py`), prompt in `otto_mask_runway.txt`, cut out by `otto_key.py`.

| File | What | Frames of the take |
|---|---|---|
| `otto_mask_full.webm` | everything, clear ground | 0-96 |
| `otto_mask_pull.webm` | mask on, the hand comes, the mask goes down, the grin | 14-47 |
| `otto_thumb_up.webm` | the hand leaves the mask, a fist, the thumb | 48-79 |

| Frame | What happens |
|---|---|
| 0-18 | he only looks; hold frame 0 as long as the line needs |
| 19-30 | the hand rises to the mask |
| 34-40 | the pull; the grin is there from 38 |
| 40-47 | hold; the small sparkle comes |
| 48-58 | the hand goes down, a fist |
| 60 | the thumb pops up (settles at 66) |
| 66-96 | still; hold any of them |

- Only the arm and the mask move. The head, eyes and body stay on the same pixels: eyes at (448, 818) and (633, 818), the mask's lower edge under the chin at y 1121.
- The figure is cut by the frame's bottom edge: keep it there, or behind a counter.
- A new drawing every 2 frames. Played one take frame per film frame at 30 fps it is brisk (*Ruby TV 1*).
- The pull alone, without the thumb: stop at 47. The thumb alone: start at 48 from a masked-down Otto.
- In *Ruby TV 1* the blink and the raised brow over the mask are drawn in code (`ruby-tv/01-otto/film/film.py`, `one`).
