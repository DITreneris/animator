# ONE MORE.

A 7.5 s seamless loop (1080×1920, 30 and 60 fps, 3/4 at 120 BPM, five bars) from 16 generated
frames of a man whose brain, in a brass bowl, drinks for him: a string over a pulley, brass tongs
holding a cognac glass, a red tube from the chin to bellows behind the head.

## Build

The 16 frames are one drinking cycle on one painting (below the collar they are pixel-identical),
but the generator redrew the brain in each one, so the loop is a rig from one master (`drink_01`),
with every motion a function of one clock (`src/timeline.py`).
- `drink_10` gives the glass's rest angle and the closed mouth.
- An empty-glass edit of `drink_01` (Gemini; only the glass is used) makes the glass one rigid
  drawing, and the cognac is drawn in code.

The chain:
- the brain tugs three times and leans back, and the rope snaps taut;
- the two-link tongs bring the glass to his lips (the bar about the collar, the jaws about their joint);
- the jaw drops and he drinks two gulps while the glass tips up to 17° about the lip;
- he swallows, the brass fitting kicks, and an amber slug climbs the tube, reddening;
- the bellows heave, the brain flushes, his head sinks back with a small smile;
- the glass is lowered and refills up its stem to the brim (the machine never runs dry);
- he refuses: the head turns away, lips pressed, the eye away, then a held moment and a blink;
- the eye flicks back to the glass on the first tug.

The camera breathes 100–112 % about the forehead with the drink. The grade warms at the reward
and goes cool and grey at the refusal. The title "ONE MORE." sits at the top. The maker's plate
PROMPTANATOMY.APP is on the wall by the stand.

## Sound

Close sound: clink, gulps, swallow, glug, bellows, ratchet, refill gurgle, rope creaks and
twangs, pulley squeal. Music: a tavern waltz on a detuned upright piano (F | F | B♭ | C7 | F).
It sags a quarter-tone through the refusal and snaps back in tune on the yank. Measured after
AAC: −15.0 LUFS, −4.0 dBTP. `loop_gate.py` passes at 30 and at 60 fps.

`./build.sh` rebuilds everything. The cover is `one_more_cover.png` (the reward peak).
