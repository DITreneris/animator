# Don's library faces on a painted head (reusable)
For any Gemini picture of Don whose face stays the same too long. Takes off the painted features and lays a face of the uptimez library v2 (`don_faces_library_v2.png` has the numbers) under whatever stands in front of the head.

    import dface as DF                      # UPTIMEZ_CANON = the uptimez checkout
    DF.put(key, picture, face, cx, cy, skin_width, seed=(x, y), box=(x0, y0, x1, y1), ylim=y, rects=(...))

- `seed`: a point on bare skin; `box`: round the head; `ylim`: features start below it (keeps bump and shine); `rects`: features that touch a collar or a hand; `blush=True` takes painted blush off.
- Values that work: `mom-don` pictures and the interview (3/4 head, `sx=.95`) and the zipped vest are in `ruby-tv/05-alpha/film/film.py` (`df`, `tvdon`, `zipped`).
- Look at the lower edge at full size: the library cuts the lip and tears of face 43 (`cry()` in `film/cover.py` closes them).
- Change the face on each beat. Used in: Ruby TV 5, 17 faces.
