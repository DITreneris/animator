# The roof terrace set — draft v1 (16 Dec 2026)

**Status: LOCKED 16 Dec (Tomas, /grill-me, D17): as drafted, day, no stair door, the near table cropped.** The numbers below are the set; a change goes through this page first.

The terrace frames *The Big Bang* (E17): frame 0 and the last frame are here, and the blast sits
between them. See [`../the-big-bang/the-big-bang-concept-v4.md`](../the-big-bang/the-big-bang-concept-v4.md) §9.
The building set already decided this place exists — "a deck, a railing, tables and chairs, planters,
string lights, the lift's machine box with the stair door", for later episodes
([`building-set.md`](building-set.md), 15 Dec, Tomas: *"kad ateityje ten galėtų žmonės bendrauti"*).
That was the terrace at **building scale**, in the bird's-eye frame. This page is the terrace at
**character scale**, so two people can stand on it.

Drawn by [`../src/tr_set.py`](../src/tr_set.py) — a staging sketch, not a drawing script for a film: the
cast there is flattened into silhouettes to measure marks and framing, so it pins no hands edition and no
shot is built from it. Sheet: [`tr_plan_v1.png`](tr_plan_v1.png) (the roof from
above), [`tr_sil_T0.png`](tr_sil_T0.png) (the two-shot, cast as silhouettes), [`tr_sil_T0_270.png`](tr_sil_T0_270.png)
(the same at 270 px).

## The rule this page exists to keep

**The character-scale terrace must not contradict the bird's-eye terrace.** Every number below is
read off `src/bld_set.py` `roof()`, in building metres (the building is 16 m across the front, 10 m
deep, 6 floors of 4 m):

| Piece | Building metres (bld_set) | On this set |
|---|---|---|
| Deck | x 6.2 … 15.0, y 1.0 … 9.0 — the front-right two thirds | the floor, boards running away from the camera |
| Lift's machine box | x 1.0 … 5.4, y 5.0 … 9.4, 3 m high, stair door on its right face | back-left, clipped by the frame's left edge; the way people arrive |
| Planters | the back edge, y 7.6 … 8.8, at x 7.0, 10.0, 13.0 | behind the camera in T0; one is read at the left |
| Round tables | (9.0, 3.4) and (13.0, 4.6) | the first stands behind the two men; the second is right of frame |
| Railing | the front edge (y 0.6) and the right edge (x 15.4), posts and a top rail | behind them, the city seen through it |
| String lights | the box to the front-right corner | one slack line across the sky |

## The world

The 16:9 world, 960×540, as the Blueprint's. The 9:16 cameras look in through `pt_room.view`.

| Line | y | What |
|---|---:|---|
| Horizon | 270 | eye level, just over the rail. **Heads break into sky above it** |
| Rail top | 304 | the top rail |
| F (deck's far edge) | 400 | the parapet rim; the deck starts here and comes toward the camera |
| MID | 458 | where the two men stand — 2.2 m in from the rail, one step from it |
| FRONT | 500 | free. Kept for a third body or a near prop |

Screen x 150 … 900 is the deck's 8.8 m, so **85.2 px to the metre** across.

## Homes (x, feet, scale)

| Who | x | Feet | Scale | Why |
|---|---:|---:|---:|---|
| Father | 440 | MID | **0.581672** | his canon scale, untouched (`dh_cast.father`) |
| Client | 575 | MID | **0.52** | his canon scale, untouched (`client_ps.client`) |

Both on one plane, 135 units apart. The Client is a head over Father and half again as wide — the
rigs' own proportions, nothing invented here. Measured in T0: the Client 233–501 px, Father 30–182,
neither cut at an edge, both heads clear of the top.

They stand **side by side at the rail, not facing each other.** The Client looks at Father
(`look=(-0.7, 0)`); Father looks out over the city (`look=(-0.8, 0)`) and does not turn. That is the
scene: a man making a threat to someone who is not listening to it.

## Cameras (cx, cy, zoom)

| Cam | Numbers | Job |
|---|---|---|
| **T0** | (523, 304, 1.95) | **frame 0 and the last frame.** The two-shot at the rail, sky over them, the deck 19 % of the frame |
| T1 | (440, 400, 2.60) | the invoice: Father's hand opening over the rail |
| T2 | (575, 395, 2.50) | the cup: the Client's fist |

**T0 is used twice and must be the same twice** (concept v4 §9.2): the closing shot is this camera and
these two marks, not a new angle. One thing has changed between them, and it is the only thing: Don.
So the Client's hand returns to its frame-0 state at the end — a fresh cup, or the same fist opened on
the rail.

## Light and colour

Day, flat, cold. Sky `#6B94B3` to `#C2CCC7` downward. The city beyond: low blocks, each its own
colour around 0.43–0.56 grey-blue (lesson 244), tops below the horizon, a few lit windows, haze
toward the horizon so it never competes with the men. Deck `#A38066`, boards at 20 % ink on the
vanishing point x 480. Railing `#CCD1D9` over ink. Contact shadows at both marks (lock v3: a soft
spread and a tight core).

**The terrace is deliberately pale and empty against the office.** The room is warm, crowded and
boxed in; this is cold, open and nearly bare. That contrast is doing the frame story's work, so do
not dress the terrace up to make it interesting.

## Props on this set

| Prop | Where | Note |
|---|---|---|
| Paper coffee cup | the Client's hand | crushed at 0:01. **DOWNTIME**'s cup — the café across the corner is the series' own brand (`building-set.md`) |
| The $80 invoice | Father's inside pocket | one loose sheet. Taken out, crumpled, released over the rail at 0:03. Needs its own prop sheet |

## Hand jobs this set creates

Three, all Gemini paints on this set's work frames, cut out with the prop (the hands rule, 10 Dec):

1. the Client's fist closing on the cup (T2)
2. Father taking the sheet from an inside pocket (T0)
3. Father's hand opening, the crumpled sheet leaving it over the rail (T1)

## Decided (16 Dec, /grill-me)

| # | Item | Pick |
|---|---|---|
| 1 | The numbers | locked as drafted |
| 2 | Time of day | **day** — E16 is night and its throne says REVIEW TOMORROW, so E17 is the next day |
| 3 | The stair door | not seen: the scene starts with them there |
| 4 | The near table at (13.0, 4.6) | cropped out of T0 |
| 5 | **The last shot's state** | T0 with **a column of smoke rising from the 6th floor** over the rail behind them; both men clean. Frame 0 has none. One smoke layer, drawn on this set, is the only new piece |
