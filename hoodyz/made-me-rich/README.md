# My AI Made Me Rich

20 seconds, 600 frames, 30 fps, 1080×1920. Hoody says "Make me rich!", hands over the $100, and the graph hits a million. The cut drops him on the church steps. The bar flips OUR MONEY → ITS MONEY. The robot takes the last coin out of the cup, match-cuts it into a slot machine, and jackpots. Hoody shakes an empty cup.

This is a Node canvas snippet (`@napi-rs/canvas`), not the pycairo rig. It does not import the other episode folders. Frame 0 and frame 599 are different on purpose.

## Status

V4 is a snippet only, not a series-gate pass. V5 is a separate gated rebuild in progress: `v5/` now contains the concept, gates, props, sheets and animatic work, while `v4/` stays untouched as the moving board and acting brief.

- In this folder: `v4/` source, cast sheets, review loops, keyframes, and `RICH_v4_No_Voice.mp4`.
- Also in this folder: `v5/` gates and animatic source for the planned series rebuild.
- Not in this folder: `My_AI_Made_Me_Rich_v4.mp4` (speech) and `RICH_v4_Silent.mp4`. `v4/package.py` asserts all three.
- Voices in `v4/voice.wav` are Flite (`rms` for Hoody, `slt` for the robot), kept so a rebuild can skip Flite. They are not Tomas's recordings.
- Last bet, F462–482, is 0.70 s. The motion floor for a shot is about 0.8 s, and this beat is an insert, not a named hold.
- `v4/board.py` prints the in-point (`a/30`) in the seconds slot, so shot 1 reads 0.00 s and shot 15 reads 18.30 s.
- `v4/package.json` still says 3.0.0. The titles say V4.

## Rebuild

From `v4/` on Linux, with Node, Python 3, FFmpeg (libx264; Flite only if the lines change), and DejaVu Sans Bold:

```bash
npm install
python3 -m pip install -r requirements.txt
bash render.sh
bash encode.sh
python3 board.py
python3 previews.py
python3 package.py
```

`encode.sh` writes the three masters. Selected frames: `bash render.sh 58 61 264 297 378 419 461 462`.
