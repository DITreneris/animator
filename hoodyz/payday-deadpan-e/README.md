# PAYDAY • Deadpan E

A 19.2-second seamless loop for ME + MY AI. The film has 577 frames at 30 fps, 1080 × 1920 pixels, BT.709 video and 48 kHz stereo effects. The board in this archive uses frames from that same cut.

## What to watch

- Hoody works the crank one-handed. As the resistance increases he plants his other hand on the bench. Only the final jam makes him grab the wheel with both hands. The boss closes his eyes for a sip at the peak of that effort.
- Each order starts with the boss's finger. MY AI looks down and heads for the press. The rider and platform cross in front of the belt.
- The loads contain 3, 6 and 12 coins. The boss takes 14 in total and makes room for his own leaning stack. The manager recounts the first coin and eventually wraps both arms around all seven. MY AI keeps the twenty-second coin. Hoody earns zero.
- The last coin is 18% larger than in D. MY AI closes its grip at frame 385 and secures the coin at frame 399. Hoody holds his smile for another 12 frames, eight more than before. He looks at his palm, looks at MY AI and goes back to work under the raised thumb.
- On replay the crank, die and incoming coin continue across the cut. The lift and the stacks on the upper floors reset visibly.

## Since E (branch hoodyz-payday-deadpan-e-r1)

- r1–r3: evening sky, no game tones or sweat, uneven breathing; the warped clock (`loopback.py`) adds a reaction beat and a loop reset in which the boss and the manager tip their piles into their desk drawers; manager hands on both sides of his stack; a 1.5× push-in on the basement.
- r4: MY AI is a vending machine. It takes the coin from Hoody's palm and posts it into its chest; an "Employee of the Month" frame with his photo slides out of its side and goes into his empty palm (`award.py`). He looks at us, blinks, hangs the frame on a nail, and while the building resets it melts away.
- r5: a flicker of hope on Hoody's face as the frame comes out; the lift rides play 1.3× faster (`edit.RIDES`; 1.7× sped up his crank too much), 20.6 s → 19.2 s; a smooth wax melt; the coin shows in a window in MY AI's chest (r5c, after the cold test).

## Build on Linux or WSL

Use a local checkout of [DITreneris/animator](https://github.com/DITreneris/animator/tree/a497fc09ae996cd94677011fb675754e6fa5ce45) matching the seven files in `source-lock.json`. This episode reads the original cast, drawing kit, font and technical checks from that checkout. Those files are excluded from the archive. The setup script leaves the checkout unchanged.

Install Python 3.11–3.13, venv, Python and Cairo development headers, pkg-config, Fontconfig, libsndfile and FFmpeg with libx264 and AAC. In the extracted episode directory run the following command. It creates or reuses the environment, installs the dependencies, runs the checks and renders the film.

```bash
bash setup.sh /absolute/path/to/animator
```

With a prepared environment the equivalent commands and final checks are below.

```bash
export ANIMATOR_ROOT=/absolute/path/to/animator
export FONTCONFIG_FILE="$PWD/out/fontconfig.xml"
python check.py
python render.py
python "$ANIMATOR_ROOT/hoodyz/qa.py" renders/Payday-Deadpan-E.mp4 577
```

Keep assertions enabled. Use `python render.py --board-only` for the board and review frames, `--silent` for the picture pass, `--remix` for a new effects mix over the current silent cut or `--no-rail` for a version without the header. Each render replaces that cut's outputs.

## Optional comparison

After rendering E run `python compare.py /path/to/Payday-Deadpan-D.mp4` to create `Payday-D-E.mp4`. Supply the 17.6-second D master (528 frames) and FFmpeg with drawtext. The default typeface is DejaVu Sans Bold. Pass `--font` to set its path.

The five excerpts show D above E at their original speeds. Each pair lines up on its main action. Several events happen at once, so the review revisits the same seconds on different floors. Only E is audible.

## Source map

| File | Purpose |
| --- | --- |
| edit.py | Maps performance cues to film frames. |
| motion.py | Defines the drive, resistance, hand positions, payloads, counts and gaze. |
| antique.py and mint.py | Draw the pressure gauge, steam, belt, die, lift and payouts. |
| cast.py and rig.py | Pose the four characters using the original Hoodyz drawings. |
| draw.py and episode.py | Draw the room and composite the shot. |
| sound.py | Synthesize contacts, steam, lift, coffee and confirmation tone. |
| export.py and render.py | Encode the film, generate review images and verify streams. |
| check.py and tests/ | Verify the dependencies, rig, mechanism, contacts and timing. |
