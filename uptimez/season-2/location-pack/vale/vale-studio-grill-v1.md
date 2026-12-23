# Mr. Vale's place: set grill v1 (22 Dec, Tomas /grill-me)

One flat, two rooms: the podcast studio, and a living room for evenings with friends and gossip.

| # | Decision | Pick | What it changes |
|---|---|---|---|
| 1 | What the living room says | **Empty, and it fills up**: one chair in *Word of Mouth* #1, a new thing every episode, full by #6 | their money is seen without a word; one plate, the furniture as layers |
| 2 | Layout | **Two frames** (Tomas: "so friends can be invited in the evening to hang out and gossip") | people stay big in 9:16; the living room has an evening light |
| 3 | The TV | **In both rooms**, the season TV (`split/s2_tv.py`) | the podcast: the sponsor, or a guest on a call; the living room: Ruby's show, the subject of the gossip |
| 4 | Who comes in the evening | **Ruby and one or two neighbours** (Benny, Otto, Flora in turn) | the next sponsor comes out of the gossip. Never the Client: he must not see Ruby off air (S6) |
| 5 | Reusable clips | **Four, Vale alone:** switches the mic on and speaks · brushes off dust that isn't there · answers the phone · greets guests in the evening | Runway moves him only; text, neon and the TV picture are laid on in code |

From existing rules, not asked: marks for one and for two guests in both rooms; no closing clip (the films loop); at most two
files per Runway upload; every spend on Tomas's yes with the price; the dust brush needs its hand row first; no badges, no brands;
nothing in the room comments on Vale's private life (S14).

Replaces: the flat podcast wall of `wom_sting_v1.py`, and "Vale's desk" in #1 and #5. The sponsor card moves to the TV,
except in #6, where the falling card is the joke.

Open on purpose: which thing arrives in which episode; whether the gossip evenings become shorts of their own.

First step, on his word: two work frames (the podcast with one and two guest marks; the living room empty and full), then the
Gemini orders made from them.

## Work frames v1 → v2 (22 Dec, an outside review, Tomas: "tobulinam")

Code: `vale_set_v2.py` (v1 stays as the first layout). Frames go to `work_v2/`, rebuilt by the script.

| Point | v2 |
|---|---|
| People bigger | a full-size seat is 636 px from crown to table (v1: 530, +20 %); guests in a two-guest frame are 0.86 of it |
| The sponsor TV | podcast only: outer width 572 px (v1: 790, -28 %), an exception to the season's TV rule; the living room keeps the rule |
| The table | walnut, rounded, 290 px of front (v1: 528); hands lie on it |
| Guests cut at the waist | kept: in the living room a low marble block hides the cut |
| Hands | Vale and Benny have a "hands on the table" cell in the v1 body sheets; Otto and Flora sit with their hands down |
| Microphones | on folding arms, brass rings |
| New prop | the gold mouth on a black plinth: the show's trophy, on the shelf over Vale. Second use: a prop for gags (D93) |
| Living room stages | 1 one chair, bare wall · 2 a second chair, Otto's sweets · 3 a third chair, Flora's roses · 4 navy wall, emerald sofa, brass lamp, curtain, Benny's bagels · 5 marble, brass deco lines, the club's lion · 6 the whole wall becomes a window on the city |

Marks are checked by the script (faces clear of the app's buttons, x < 940, and of each other); two planted faults are caught.

Not solved in code, for the Gemini orders: clean cut-outs (Vale's crown is cut by his sheet's cell), Flora's table pose on her current look,
Otto's hands on the table.

## Gemini order 30 back (22 Dec): `gemini/`, `vale_plates_v1.py`

Every table line is within 2 px of its expected place (1080x1920), so the seats and the people of v2 fit without a change.

| Paint | Verdict |
|---|---|
| 30a one guest, 30b two guests | proposed; 30b changes 0.06 % outside the guest chairs |
| 30c with the plaster texture | proposed for episode 1; the flat take kept aside |
| 30e navy wall, sofa | proposed for episode 4 |
| 30f panels, corners, meander rug | proposed for episode 5; it came with a wooden table, the marble moves to episode 6 |
| 30a take B (came 21:34) | spare: same geometry, slightly different light; A is closer to 30b |
| 30d three chairs | rejected: painted over the sofa room instead of the bare one. Came back twice on the wrong room: closed in code |
| 30b flat take | not used: another finish than 30a |

4 and 5 came back with an open table on legs. Seated half figures would have no legs under it, so `closed_table()` closes the front in code.
Rooms 2 and 3 (21:37): `vale_chairs_v1.py` puts the painted orange and blue backs on the white chair's own legs in the bare room (`30d_living_2.png` one guest, `30d_living_3.png` two). 30e take B is the same picture as the picked one (0.03 % differs): spare.
Room 6 (21:40): the window, curtains and marble block came back painted into the chairs room; `vale_room6_v1.py` moves them into room 5 (`30g_living_6.png`), the city softened behind the faces. All six rooms are in. Next: order 31 (people and props).

## Order 31 back (21:53): `gemini/people/`, `vale_people_v1.py`

| Sheet | Picked | Spare |
|---|---|---|
| 31a Vale talks | the take with teeth in the open mouth (same body as the gestures) | the clean-edged PNG (smaller, another line), the take with the angry open mouth |
| 31b gestures | A: button, phone, welcome; B: dust (he turns his head, the fingers touch the shoulder) | the other cells |
| 31c Flora, 31d Otto | one take each, all four cells good | |
| 31e props | A: microphone, mug, vases, bagels, the smug lion; B: the three envelopes (the third really is a brick) | |
| extra sheets | the sweet jar with the brass lid (rooms 5 and 6) | lamp, telephone, briefcase, bell, carafe, pen: not in a script, kept |

Stills in `work_people/` (not committed). The button and ON AIR (off / on) are code. Next: the first Runway sting, mic on (`S1_start` -> `S1_mic_on`), on his yes to the price.
