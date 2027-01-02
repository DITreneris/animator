# DJ Jay 3: *Bugs, Baby*
**Film approved** by Tomas, 31 Dec 2026 (v9). 29.43 s, 883 frames, 1080x1920, 30 fps, a loop, -14.9 LUFS.

    UPTIMEZ=<checkout of DITreneris/uptimez> sh build.sh     # film and covers, about 10 minutes; `check` draws one sheet of frames

Three clips are not in git: [`local/README.md`](local/README.md). The checkout of `uptimez` needs `gags/library_v1/dad_revolver` (branch `reuse-dad-revolver` until it is merged). Jay, the studio and his mouth come from film 1, the cans and the cover's title from film 2, Father's office from `episodes/inserts/word-of-mouth`.

| s | Picture | Line |
|---|---|---|
| 0:00 | Father polishes a revolver; nervous Jay on the television above him jumps | Father: Boo. |
| 0:02 | Jay on air with a black eye and a plaster | Today we are watching... Don's new hit! Five out of five! |
| 0:06 | the clip, with a music-channel title: DON / "Bugs, Baby" / UptimeZ Inc. | |
| 0:12 | zoom into Father's head on the slot machine; it becomes the real one, -$1,000,000 on his TV | |
| 0:14 | Father, the revolver in his hands, then on the desk; he points | My money. / Visit him. |
| 0:18 | two guards nod, one after the other | |
| 0:19 | Jay; the guards behind him; a sixth can | Best song EVER! / Six out of five?! |
| 0:22 | shaken by his legs, then a close-up upside down | I don't understand! What's going on?! One! One out of five! |
| 0:27 | one can is left; the camera pulls back into Father's television, snow, 0:00 | |

- `filmas3.py` is the film, `garsas3.py` its sound, `cover3.py` the three covers (A is used). They load, one into another, `zoom3b.py`, `zoom3.py`, `board3.py`, `lenta3.py`, `veidas3.py` and film 2. `keliai3.py` holds the paths. One namespace: search for a short name before using it.
- `veidas3.py` puts the black eye and the plaster on every face in Jay's library, from one Gemini picture. `skuduras.py` mends the frames of Father's clip (the cloth no longer jumps from his hand).
- `gemini/`: Jay's black eye, Father with the revolver (two pictures; the clip was made from them). `voices/`: Kokoro takes and the scripts that made them. Father: `am_onyx` 0.55 + `bm_george` 0.45, three semitones down.
- Comments in the code are in Lithuanian.
