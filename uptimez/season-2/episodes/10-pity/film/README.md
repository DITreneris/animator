# E10 *Pity*: the film's code

`sh build.sh OUT.mp4` draws all 1052 frames at 1080×1920, mixes the sound and joins them (about 10 minutes; **one render at a time**, two together run out of memory). Run everything from this folder: the files are read by their plain names.

**Not in git:** the song. Put `inst.wav` and `voc.wav` into `local/`: "Bugs" (Tomas's `Bugs.mp3`, md5 `ab6b1d3e47ff499dec2bcc51dc1c4545`) decoded with `ffmpeg -i Bugs.mp3 -vn -ac 2 -ar 44100 bugs44.wav`, parted by `made_with/song_split.py 0` … `7` (model `UVR-MDX-NET-Voc_FT.onnx` from the sherpa-onnx releases, saved as `voc.onnx`), then joined by `made_with/song_join.py`.

| File | What it holds |
|---|---|
| `stills.py` → `motion.py` → `place.py` → `hands4.py` → `dondrive.py` → `motion3.py` → `jump.py` → `neon10.py` → `people10.py` | each imports the ones before it: cut-outs, the car, the street, the cup, Don in the car, the rope, the landing, the neon, the people |
| `film.py` | the shots, the lips, the bubbles, the shot list. `python3 film.py sheet "[('4',1.3),('7b',.5)]" 2 380` draws stills into `v1.png` |
| `top10.py`, `lady8.py`, `coin9.py` | later versions of shots, run inside `film.py` in this order; **the last one wins** (`s3a` is in `coin9.py`, `s4`, `s7b` in `top10.py`, `s5b` in `lady8.py`) |
| `polish.py`, `dadhands.py`, `shot6g.py` | Dad's faces and hands, the keys and the page |
| `mix.py` | effects and voices; `mix_song.py` lays the song's bars on the film's 14 bars and makes `film_a.wav` |
| `gatedata.py` | the real cuts and mouth boxes for `tools/motion_gate.py` and `tools/animation_check.py` |
| `cover_e10.py`, `cover_final.py` | the three covers; the chosen one |
| `made_with/` | how the pictures, the voices and the stems were made: for reading, their paths are the old ones |
