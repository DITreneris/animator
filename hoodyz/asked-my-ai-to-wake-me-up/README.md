# I Asked My AI to Wake Me Up

V7 repair of the V6 drop. 435 frames, 30 fps, 1080 × 1920. `final.mp4` is the sound master. The intermediate `HOODYZ_Wake_V6.mp4` is silent. Masters and the frozen V6 drop stay local. MY AI is drawn with `kit.robot()` at 0.6 of Hoody. Shot list: `beats.csv`. Current prop designs stay in the film until a pick.

## Rebuild

On Linux / WSL, from this folder:

```
AUDIO_PY=$HOME/bpvenv/bin/python DRAW_PY=$HOME/bpvenv/bin/python bash build.sh
ASR_DIR=/tmp/asr-models/sherpa-onnx-whisper-base.en DRAW_PY=$HOME/bpvenv/bin/python bash check.sh
```

Needs Pycairo, NumPy, DejaVu Sans, FFmpeg with libx264 and AAC. Lilita One is not installed on the repair machine, so labels stay DejaVu Sans.

## Kit and voice

`kit.py` is the Make It Original copy from `whos-a-good-boy/v3` (`v.py`, `chars.py`), not perfect-date. Opening lines are Windows Zira takes in `vo/`, used because Flite `Seven` is heard as `7` and fails the letter-only ASR gate. That remains an editorial placeholder until a recording arrives.

## Gates

`check.sh` runs `gates/qa.py`, room tone, `safe.py`, `deadzones.py`, `gates/motion.py`, `gates/continuity.py`, and `anatomy.py`. Hoody arms start at the hoodie shoulders, use Token Limit v3 IK, a navy cuff at the wrist, and Gemini cut-outs in `hands/` (`hoodyz/assets/hands-gemini-v1`): fist `H12`, reach `H8`, palm `H6`. The hand follows the forearm within 17 degrees; anatomy fails above 35, and fails if a wrist misses its target. MY AI arms start at the robot shoulders, length 68+68, joint ring at the wrist. MY AI grab is Gemini claw `R1`. MY AI idle is the series mitt from `perfect-date/characters/myai.py`, thumb turning with the forearm. Two hands per character. A rounded-rectangle stamp or knuckle parody fails A5. Protect list: `CONCEPT.md`.

## Key frames

```
python3 film.py 116 138 218 265 312 342 424
```

Inspect `/tmp/NNN.png`.
