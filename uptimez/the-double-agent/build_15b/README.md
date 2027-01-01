# How 15b was built (31 Dec 2026 – 1 Jan 2027)

The scripts of the working session, as they were run. They still hold the session's paths (`/tmp/b15`, `/tmp/aud`, `/tmp/ac`):
**the film has not been rebuilt from a clean checkout.** The drawing code itself is in `uptimez/src`.

1. Ending stills: `PYTHONPATH=. python3 da_split_end.py s8r|rest|pam <dir> canon desk gem low seat [leans]` (1080: the same with `HD=1`, `hdstills.sh`).
2. `srv2.py`: one process that sets the film up (about 22 min) and then runs jobs; `do.sh name job.py` hands it one. It dies with the session: check that it lives before a job.
3. Raw drawings, 540: `jw20.py` → `w20.py` (`ONLY` names the shots) → `x20.py` (the shot list `WORK`, setup from `j1.py`, `j2.py`, `list3.py`).
4. Bubbles and sound: `bld2.py` (order and lines: `src/da_15b_parts.py`). 8.1h without the server: `hold81.py`, `bub81.py`.
5. 1080: `mkhd.py` writes `xhd.py` and `whd.py` from the 540 ones; `jhd.py` draws, `bldhd.py` adds the bubbles with the 540 film's box sizes; `cmp.py` and `cmpF.py` hold every frame against the 540 film.
6. Music and mux: `src/da_music15.py music/double-agent-theme-a.mp3 15b1|15b2 dry.mp4 dry.f32 out.mp4`.
7. Gates: `tools/motion_gate.py FILM --cuts cuts_15b1.json`, `tools/loop_gate.py FILM`.
`cx.py`, `list.py` and `list2.py` are read by the scripts of steps 3 and 5.

8. Covers: `src/cover_da15b_parts.py`, run by `jcov.py` in the server after step 3's setup.
