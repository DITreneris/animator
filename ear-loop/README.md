# Ear loop (working title: ECHO CHAMBER)

An ear, a linkage of ivory ossicles, a brain on a balance pan, a rope over a pulley to a lever, a bronze
bell, in a gothic oak niche. 7.5 s seamless loop, 9:16, 1080×1920, 30 fps.
**Stage: measurements and plan (1 Dec). Nothing built.** Sources: 16 generated PNGs, kept local in
`sources/` as `ear_01.png` … `ear_16.png` (git-ignored). Built by `docs/rules-loops.md` §7–§10.

![the 16 frames](board/contact_sheet_16.jpg)

## Measured (`src/measure.py`, `src/reg.py`)

| | |
|---|---|
| Step between neighbours (266×266 mean abs diff) | median 8.42 |
| The join 16→01 | **14.04: larger than the median step. The set does not close** |
| Still areas between neighbours | cabinet top 12.2, left pillar 8.4, base 8.7, back wall 5.9 |
| The cabinet itself | shifts up to 35 px between frames; its right pillar stands anywhere from x 912 to x 1039 |
| Cause and effect | the brain's pan does not move (rope knot y 1061–1086, noise); the lever's knot sits at y ≈1343 in 11 of 16; the bell leans both ways (centre x 492–563) with nothing pulling it |

**Sixteen renders, not sixteen frames**: the heart loop's case (lesson 275), not SELF-MADE MAN's. The
build is a puppet from one master: `ear_01` (bell hanging straight, the narrow cabinet group, the
reference for the shifts). Every motion is code on the frame clock; the other 15 are reference only.

## The machine, as built

It hears its own bell. The bell strikes → rings of sound rise up the niche → the eardrum flutters →
the ossicles press the stirrup into the brain → the pan tips → its right end lifts the rope → the lever
swings the bell → it strikes. One cause per effect, shown travelling.

## Clock

225 frames = five bars of 3/4 at 120 BPM, 45 frames a bar, 15 a beat; one strike per bar.

## Needed from Tomas

One edit of `ear_01`: the bell, its yoke-lever and the rope removed, the niche's back wall continued
behind them (prompt in the reply of 1 Dec). The bell, lever and rope are then cut once from `ear_01`
and moved, and the rope is drawn in code.
