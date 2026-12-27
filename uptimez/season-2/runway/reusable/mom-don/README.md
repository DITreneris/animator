# Mom looks after Don (reusable)
Tomas's Gemini pictures (order 48, 27 Dec 2026): both stand in Ruby's studio, one framing for all, so any two are layers of each other. Everything at 1152x2048. Hands are painted; none is code.

| File | What |
|---|---|
| `mom_rub.webm` | Mom rubs the bump on Don's forehead with her thumb: 8 pictures, 15 fps, a loop, clear ground |
| `mom_lick.webm` | Mom licks her thumb: thumb up, two strokes, a shine; 29 pictures, 30 fps, 1430x1424, clear ground. Use the upper two thirds: below that a bit of the armchair is left |
| `don_alone.png` | Don alone with the bump, his whole arm; for entrances and flinches |
| `g48.py` | `fig(name)` cuts a picture out of the studio; `don(fig("a.jpg"))` gives Don alone; `scrub` splits the napkin arm |
| `lickb.py` | `frame(t, (alpha, colour))`: the lick in layers (hand, tongue, plate); times in `MOVE` |
| `gemini/` | a: Don guilty, Mom stern; b: licks her thumb; c: Don grits his teeth (not used yet); d: the napkin on the stain; rub_01-08 |

- Don's face in all of them is one painting: change it with [`../don-faces-on-paint`](../don-faces-on-paint/).
- Needs `ruby-tv/05-alpha/film/set/plate_empty.webp` (the empty studio). Used in: Ruby TV 5.
