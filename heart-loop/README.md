# The Heart That Operates Itself

![cover](heart_cover.png)

A clockwork cabinet: an ivory mechanical hand holds a wax heart model; a rope runs from its wrist to
a crank on a paddle wheel in a glass sphere of crimson liquid. The wheel pulls the rope, the rope
closes the hand, the hand presses the heart, the liquid climbs the tubes, and the wheel turns again.
The story is a circle, so the film is a loop. 7.5 s, 9:16, 1080×1920, 30 fps, for TikTok, Reels and
Shorts.

The pictures are **AI-generated stills** made by Tomas; the motion is code.

## A puppet, not a morph

The first set was 16 generated "frames". Measured, they were 16 separate renders: the parts of the
cabinet that must stand still changed by 5.0 a step against 8.3 for the whole frame, the hand
squeezed four times per wheel turn at crank positions unrelated to the rope, and every heart had
different veins. Sequenced or morphed, the set boils and the cause and effect is wrong.

So the film is built from **four stills of one drawing**: a master, and three edits of that master.

| Still | What it is | Used for |
|---|---|---|
| `A_master.png` | open hand, crank up, rope | the plate everything sits on; the crank is cut from it |
| `B_closed.jpg` | edit of A: hand closed | the closed pose |
| `C_nocrank.jpg` | edit of A: rope and crank arm removed | clean wood and wheel behind the rope and crank |
| `D_half.jpg` | edit of A: hand half closed | the in-between pose |

`src/prep.py` checks each edit against the master (structure correlation in the static cabinet:
0.982, 0.980, 0.985; under about 0.95 the wood was redrawn and the still should be made again),
aligns D, which came back 11 px narrower, and tone-matches all three.

## The loop

| | |
|---|---|
| Length | 225 frames = 7.5 s = five wheel turns of 45 frames; one squeeze per turn, 40 a minute |
| Plate | one cabinet, never redrawn: nothing in the set can boil |
| Crank | cut from the master, turned rigidly about the hub |
| Rope | drawn in code from the wrist lever to the crank pin, always taut |
| Wheel | one dry paddle from the still, repeated eight times, tinted where it runs under the liquid |
| Hand | three drawings held in clockwork steps (open, half, closed) as the pin pulls through the bottom. Never a cross-fade: with two drawings the fingers showed in two places at once |
| Liquid | climbs both tubes a moment after each squeeze; two ripples on the surface in the sphere |
| Sound | a tick as the hand steps, a low double thump on the squeeze, a slosh, over a drone and a wheel creak |

Everything is a function of the frame clock with a period that divides 225, so frame 225 is frame 0
(`docs/rules-loops.md` §3, on the `loop-rules` branch). The crank starts at 66°, so the first squeeze
lands at 0.34 s.

## Build

```bash
./build.sh      # prep -> sound -> frames -> encode -> gate, about four minutes
```

| Step | Script | Output |
|---|---|---|
| 1 | `src/prep.py` | `build/{A,B,C,D}_1080.png`, aligned and tone-matched |
| 2 | `src/sound.py` | `build/heart_loop.wav`, `_x3`: three cycles written, the middle kept |
| 3 | `src/rig.py --size 1080 --credit` | `build/f/`: the 225 frames (`--stills` writes six check stills only) |
| 4 | `src/encode.py` | `heart_operates_itself_1080.mp4`, `_1080_x3.mp4`, `heart_cover.png` |

Sources and renders stay local (`sources/` and `build/` are ignored). The gate is
`tools/loop_gate.py` on the `loop-rules` branch.

## Status

v02 delivered 1 Dec. Loop gate PASS: seam 0.90 against a worst interior step of 2.25, 225 frames
decoded and declared, BT.709, −14.5 LUFS, peak −1.7 dBFS, five whole bars; `--validate` catches all
five planted faults.

Known and deliberate:
- The paddle wheel is a reconstruction, not the generated wheel: the still's eight paddles are
  unevenly spaced and half under liquid, so one dry paddle is repeated. Look there first.
- The edits are softer than the master (smaller JPEGs). The hand in poses B and D is taken from
  them, so it is slightly softer than the open hand.
- The rope is always drawn taut, and the crank's knot turns with the arm.
- The credit sits on the top moulding because the cabinet fills the frame; there is no title.

Not yet shown to anyone with sound on.
