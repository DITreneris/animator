# DJ Jay 2: *Bug in My Sobriety*
**Film approved** by Tomas, 27 Dec 2026 (v7). 40.4 s, 969 frames, 1080x1920, 24 fps, a loop.

    sh build.sh          # film and cover, about 10 minutes; `check` draws 40 frames on one sheet

Sofía's clip is not in git: see [`local/README.md`](local/README.md). The studio, Jay's faces and his mouth come from film 1 (`../../01-corporate-paradise/film`), Flora's bodies and shop from `characters/new_faces_library` and `episodes/inserts/r1-roses`. Python: numpy, opencv, cairocffi, Pillow, soundfile, scipy; the fonts Lilita One and Inter.

| s | Picture | Line |
|---|---|---|
| 0:00 | Flora snips a rose, then her face | What a diva! |
| 0:02 | Jay on the shop's television | DJ Jay! |
| 0:03 | Jay; Flora freezes at "new hit" | Today we are watching... Sofía's new hit! Bug in My Sobriety! |
| 0:08 | the song, 5 s | |
| 0:13 | Jay, then Sofía's eyes full screen | Oh, those eyes! / Flora: I have eyes. |
| 0:17 | | Not like THESE! (snip) |
| 0:20 | Jay, then Sofía's dress full screen | And that dress! / Flora: I have an apron. |
| 0:25 | Flora glows, makes a heart with her hands | Nobody wears it better! ...than Sofía! |
| 0:29 | her face turns over 30 frames, three snips, the shop is bald | |
| 0:32 | the studio, five cans, Flora behind him | Five out of five! |
| 0:34 | snip: his leaf falls, the cans go out | Two. ... One. |
| 0:38 | | Flora: Lunch is over. |

- `filmas2.py` is the film, `garsas2.py` its sound. They load, one into another, `uz3.py` (Flora behind Jay, the snip), `uz2.py`, `flora1-3.py` (the shop, the rose, the cut stems), `veidai4.py`, `veidai5.py` (Flora's faces), `f3poza.py` (the apron), `jaymod.py` (Jay from film 1). `keliai.py` holds the paths. One namespace: search for a short name before using it.
- `gemini/`: Tomas's pictures of Flora; `gemini-orders/`: the orders that made them. `voices/`: Kokoro takes (`balsai*.npz`) and the scripts that made them; the film names the take it uses by number.
- The cover: `cover3.py` (A v2) on top of `cover2.py` (the first three variants).
- Comments in the code are in Lithuanian.
