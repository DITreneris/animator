# Ruby TV 5: *Every Alpha Male Has a Mom*
Ruby asks Mom how she raised an alpha; three rules, and the screen above her shows Mom breaking each. 20.5 s, a loop, 1080x1920, 30 fps. Film v9 and the title approved by Tomas, 27 Dec 2026; cover ALPHA MAN (his headline).

    bash film/build.sh <uptimez repo> <out.mp4>             # needs kokoro_onnx installed (its tokenizer only)
    python3 film/cover.py                                    # covers/cover_alpha_v2.png

| File | What |
|---|---|
| `film/film.py` | the film: times, shots, Don's faces, sound |
| `film/board.py`, `gags2.py`, `cuts.py` | the frame it is drawn on; Ruby's and Mom's acting; the cut-outs |
| `film/gate.py` | every text box against the app zones; `build.sh` runs it first |
| `film/set/` | six of Tomas's Gemini pictures of Ruby and Mom, and the empty studio |
| `film/clip/` | the zipped vest from *Daddy's Home*, 20 pictures |
| `film/voices/` | the lines |
| `alpha-release.md` | title, description, comment |

Shared, on the shelf: [`mom-don`](../../runway/reusable/mom-don/), [`don-faces-on-paint`](../../runway/reusable/don-faces-on-paint/), [`live-captions`](../../runway/reusable/live-captions/). What went wrong: lesson 315.
