# Word of Mouth #1: *Dr. Otto* · script v6 (25 Dec 2026, waits for Tomas's word)

v5 after the outside audit (7.3/10) and Tomas's "proceed" (10:55). Board: `wom_01_board_v6.py`, the surgery: `wom_01_surgery_v1.py`. 24 pictures, about 28 s. Lines unchanged.

- The surgery is drawn anew: Ruby and the Client have necks and shoulders and lie on the head rest (Gemini 40a-40c); Otto stands behind the chair, whole; the set's own lamp and small TV. The big season TV only in its own shot (6d).
- 1a the faces stay readable in the dark; 1b her teeth light Otto. 3 the tooth 20 % bigger. 4c CRACK! off his brow, crumbs; 4d nearer. 5a the Client 28 % bigger. 6b a chip sticks to Otto's mirror and he never notices.
- 6d is cut in two: the TV comes on from the knock (6d), then the Client close with the phone (6e). 7: the cut TV above is out of frame, the flash bigger.
- Not taken: a frightened Client (he does not move a muscle, that is the joke), a new Mr. Vale (the audit calls him Don), fewer pain signs in 5b (his own picture).

## Rough cut v1 (25 Dec): `wom_01_cut_v1.py`
865 frames, 28.8 s, 720x1280, -15.3 LUFS, peak -1.9 dB; the seven lines recognised in the mix. Waiting for Tomas's notes.

### Rebuild
From a clean checkout, with `RW=/tmp/rw E02_CUT=<E02 rough cut v15.mp4>`: `wom_00_tv_v1.py` (needs `E02_DIR`; -> `board/wom_00_tv.mp4`), `wom_00_ruby_v1.py`, `wom_00_ruby_v2.py`, then the boards `wom_01_board_v3.py`, `v4`, `v5` (each reads the one before; `board/` is not committed), then `wom_01_cut_v1.py out.mp4` (or `sheet 0 100 ...` for a preview). Checked on 25 Dec in a clean copy with only `wom_00_tv.mp4` lent to it: 16 sample frames, one or more from most shots, identical.
