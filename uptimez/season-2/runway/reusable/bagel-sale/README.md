# The bagel sale: the Client takes it, eats, and never pays (reusable)
Runway Seedance 2.6, task 41dadee2-7f54-4cca-a981-d6b4dacdf6a7, 4 s, 720x1280, 24 fps, 128 credits (25 Dec 2026). First frame `bagel_sale_first.png` (Gemini, the kiosk from above), prompt in `bagel_sale_prompt.txt`. Tomas, 25 Dec 18:00: zoom in, keep it on the shelf, use it at the end of the season.

| File | What |
|---|---|
| `bagel_sale.webm` | the whole street, 97 frames, 24 fps, 1080x1920, no sound |
| `bagel_sale_zoom.webm` | the same with a push to Benny, his empty palm and the Client's head (frames 14-40) |
| `bagel_sale_mend.py` | makes both: the still parts from the 1080 key, the moving parts from the take; `push(im, u)` is the camera, u 0-1 |

| Frame | What happens |
|---|---|
| 0-10 | the hand closes on the bagel and lifts it |
| 12-28 | down to his mouth; Benny looks at his empty palm |
| 28-40 | he eats; the woman in purple leans in to look |
| 40-68 | Benny looks up, closes and opens the hand: pay me |
| 68-96 | the palm stays out. Any of these holds |

- Used in: Word of Mouth #1 "Dr. Otto", shot 4a (frames 8-71 at 1.6x). For the end of the season: `bagel_sale_zoom.webm`, held on 68-96.
- Past the push (650 px of 1080) the moving parts go soft: the take is 720.
- The mp4 of the take is not in git: Tomas has it.
