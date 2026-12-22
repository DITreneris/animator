# The bagel kiosk: staging v1 (22 Dec; G2b)

Tomas: the baker and up to 4 people in the queue. Four configs: **1** one customer with the baker, **2** two with
the baker, **3** three customers among themselves, **4** four standing and quarrelling. Reusable for the season
(E04, R2 gossip at the kiosk, later sales). Code: `kiosk_staging_v1.py` (marks and cameras in one table; screen
positions computed from them).

## Marks (top-down, metres; x east, the counter front at y 0)

| Mark | Where | Faces |
|---|---|---|
| BAKER | behind the counter, centre (0, 0.55) | west, to the queue |
| Q1 | at the counter, front-left (-0.6, -0.6) | east, to the baker |
| Q2c | config 2 only: beside Q1, a half step back (-1.3, -0.85) | east |
| Q2–Q4 | the queue along the pavement west of the counter, 0.8 m apart | east, at rest |

**The line of action is the queue line.** Every camera stays on its south (street) side; none goes behind the
counter. So in every shot the screen order is **Q4 Q3 Q2 Q1 | BAKER**: the queue on the left, the baker on the
right, looks toward the baker go screen-right. Someone who turns back to the queue looks screen-left.

## Camera setups

| Setup | Plate | Sees | Screen x at 540 |
|---|---|---|---|
| **A** counter | the picked Gemini plate | the baker centre (270), Q1 left (158), cheated 3/4 open to the lens | Q2c only at the edge (16): a shoulder |
| **Q** queue | **new plate needed** (order 17): the pavement seen from the street side past the kiosk's left corner, looking back along the queue | Q1 384, Q2 258, Q3 148, Q4 57; the baker off frame right (580) | all faces x < 470 |
| **INS** | any, close | the phone (0 RESULTS) with the owner's sleeve | |

## Configs → shots

| Config | Shots | Notes |
|---|---|---|
| 1 (Q1 + baker) | A two-shot; Q close on Q1 for his reaction (eyeline right, the baker off frame) | |
| 2 (Q1, Q2 + baker) | A for the baker (Q2's shoulder at the left edge); Q for the two customers' faces | A can't hold two customers whole: the plate is too narrow left of the baker |
| 3 (three customers among themselves) | Q: Q2–Q4 turned to each other (Q3 turns screen-left to Q4, Q2 back to Q3); Q1 at the counter, back turned | |
| 4 (all four quarrel) | Q wide, all four; a push-in on the loudest pair | one action at a time (who pushes, who points) |

## Open

1. Order 17: the Q plate (Gemini over our work frame, the picked kiosk's style).
2. The stand-ins are grey boxes: sizes and zones only. Real rigs and Gemini bodies come after order 15.
3. Before any board: two real camera frames on each set and two cold viewers (G2b).

## v2 (22 Dec, after the outside review; `kiosk_staging_v2.py`)

| Change | Measured |
|---|---|
| The baker moved to 60 % of the width (mark x 0.36) | screen x 326; free gap Q1 → baker 37 px at 540, for the hand-overs |
| Q1 to (-0.54, -0.6) | screen x 169 |
| Config 2 tried with Q2 NEAR the lens (-0.98, -1.6) | head 91 % in frame, **touches the BAGELS sign** (250 px²) and covers the glass case and the dome. **Fails** |
| So config 2: | **A shows the baker and Q1 only (no cut shoulder); Q2's face is in setup Q** |
| Setup Q found by search (every face x 40–455, heads apart ≥ 2 radii, the baker off frame right, biggest smallest head) | camera (1.6, -1.6) looking at (-0.8, -0.9), 36°. Heads at 540: Q1 x 398 r 43, Q2 241 r 33, Q3 143 r 27, Q4 76 r 22 (Q4 small: push in for the quarrel) |
| Order 17 | the Q plate, Gemini over `17_queue_work.png` |

A sizes are anchored to the picked plate in pixels (the plate is not metric: 1 m across = 169 px, 1 m up = 225 px).

## Setup EST: the push-in (22 Dec, Tomas's Gemini frames `Kiosk_01–04`, in `set_gemini/exterior/`)

The street at dusk, the kiosk in front of a brick wall. **One drawing at four sizes** (registered: x0.87 a step,
residual 0.7 of 255), so a push-in 04 → 01 is a true zoom, not a switch. 01 at x1.24 lands on the picked plate A
(the counter, shelves, case and dome line up), but the awning and the floor are drawn differently (residual 20):
end the push-in on a cut to A, or ask one Gemini edit of 01 to match A's awning and floor.

## Setup Q plate picked (22 Dec, Tomas: "B")
`set_gemini/queue/queue_plate_picked.jpg` = order 17 take B (dressed: the window's light pool on the pavement, worn
planks, a WC pictogram on the green door, bagels on the shelves). Its edges match the work frame `17_queue_work.png`
at 94 % (take A 98 %), so the v2 marks and the Q camera stand. The pavement where the queue stands stays plain.
