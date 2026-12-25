# Otto seen from inside the patient's mouth (reusable)
Runway Seedance 2.6, task d2186aef-eaf6-4521-96ff-42f8a82a9c3b, 4 s, 720x1280, 24 fps, 128 credits (25 Dec 2026). First and last frame by Gemini (order 39e, 39f), prompt in `client_runway.txt`, mended by `client_mend.py`.

| File | What |
|---|---|
| `client_toss.webm` | 80 frames, 30 fps, 1080x1920, no sound: he looks at the gap, grins, tosses the drill, catches it, holds it over the gap |
| `mouth_client.png` | the mouth alone on clear ground: rim, teeth (one missing, on the picture's right), gum, tongue. Anybody can stand behind it |
| `client_first.png`, `client_last.png` | the two keys, 1080x1920 |
| `make_key.py`, `otto_mouth_work.png` | the rough frame Gemini started from |

| Frame | What happens |
|---|---|
| 0-21 | he looks at the gap; hold frame 0 as long as needed |
| 22 | the grin |
| 36-48 | the drill goes up, turns over, the glove is open from 41 |
| 49-51 | the catch |
| 52-79 | the drill over the gap; hold any of them (it does not shake: add that in code) |

- For a film cut start at 18-22.
- The take's cable tore loose in frames 60-75. Three drawings are kept with it painted out, the rest is dropped. The mouth and the room come from the 1080 key, only Otto from the take.
- The mp4 of the take is not in git: Tomas has it (Runway, 25 Dec 10:02).
- The gap is the Client's (his right). Whole teeth for any other patient: `gemini-orders/s2-wom01/back/39e_mouth_02, 03, 04, 05.jpg`.
