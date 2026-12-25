# The Client's walks with the money bag (v1, 25 Dec 2026)

The Client is Father's money courier from *Follow the Money* on, so his walk with the green lion bag is a reusable asset.

## What there is

| Clip | View | Loop | Speed (feet stick) |
|---|---|---|---|
| `side` | side, walking right; `mirror=True` walks left | 32 frames, 1.33 s at 24 fps | 11.2 px/frame at clip size (225 px/s at 620 px tall) |
| `back_diag` | from behind, diagonal away, up-left (head turned left); `mirror=True` goes up-right | 63 frames | moves in depth: give a path and shrink him (`height_end`) |
| `front_diag` | from the front, diagonal toward camera | 48 frames | moves in depth: give a path and grow him; the angle drifts a little inside the loop |

Frames: `client_walks/<clip>/fNNN.webp` (BGRA, cropped, webp q92 — the source is lossy video; 6.4 MB in all). `client_walks/meta.json`: frames, anchor (ground point between the shoes), measured speed, figure height.

Code: `client_walks.py` — `over(img, clip, t, foot, height, mirror=, phase=, height_end=, dur=)`, `path(...)`, `sprite(...)`, `speed(...)`.

## Where it came from

- Keys: Gemini, three poses on flat magenta (`gemini-orders/client-walks/`, `W1_side_right.jpg`, `W2_back_diagonal.jpg`, `W3_front_diagonal.jpg`; picks 7, 4, 2 of 8).
- Runway Seedance 2.6, 720p, 9:16, 4 s, no audio, walk in place, locked camera; 3 × 128 = 384 credits. Tasks: side `4b494244-8409-4af4-b852-205e8a90b130`, back_diag `b63e54b3-c48d-433a-ab76-188fbce1a4b4`, front_diag `26a892c2-ff5e-4d0d-bcf2-b4d5d8637425`.
- Loops measured on the takes (frame `c` matches frame `a`, mean diff 1.2–1.7/255): side 20–52, back_diag 15–78, front_diag 12–60.
- The mp4s are not committed. To rebuild: `python3 client_walks_build.py <folder with w1.mp4 w2.mp4 w3.mp4>`.

## Checked

- Bag in one hand by the handle in every frame, five fingers, face and grey streak as the keys.
- Side walk on screen: the planted shoe holds within about ±20 px (heel to toe roll) through each step at 620 px tall.
- Cut-outs on dark and light grey, on the street plate and the hall still: `review/client_walks_sheet.png` (not committed).

## Not checked

- Colour against each plate: the Runway figure is a touch brighter than the painted stills; match per shot if it shows.
- Edges are fine at film size (downscaled); above clip size (upscaled) they stair-step.
- The hall walker in *Follow the Money* is not rebuilt on these yet (still OPEN there).
