---
name: "motion-polish-round"
description: "Use when a finished Hoodyz (ME + MY AI) cut feels static or Tomas asks how to add animation: measure where it is dead, agree the list, do one round, measure again."
---

# Motion polish round

For a cut that already tells the story and passes QA but feels slow or dead. Agree the number of rounds with Tomas first (two worked for *Comfort Zone* V9, lesson 291) and stop when they are used.

## Audit

1. `python3 hoodyz/motion.py film.mp4`: every half second under 0.8 that is not a named hold (the card, a deadpan).
2. The share of changed pixels per screen region in the wide shots (each character, the set's key prop, the floor), per shot. A region near 0 % is a statue.
3. Write what correlates. Usual causes: one character moves at a time; nobody reacts to anyone; the set is dead; the goal prop never moves.
4. The first three seconds are judged hardest.

## Decide

Numbered decisions, lettered options, the recommendation first. Offer, in this order of value:
- the lead acts the line in poses on its stresses (not bigger jabs of one pose);
- reactions from everyone else at named moments (a flinch at the bolt, a laugh, eyes that follow the prop);
- a living set with reasons (the goal prop sways, bulbs chase, rain splashes, a lamp blinks on thunder);
- a held prop or a stopped one that settles (a coin wobble) instead of freezing;
- impacts: a 1–2 frame squash, dust.
Closed decisions (cameras, the loop, the structure) are not reopened. Name what the rig cannot do (hair, drawstrings) instead of faking it.

## Build and check

- All polish lives in one function applied over the states, with opt-in hooks on shared kits (empty = stills draw as before).
- Check a strip of full-size frames before the render.
- After the render: the motion numbers again, the isolated-jump list (every one a declared cut or impact), the loop seam, `qa.py`, and two cold viewers on the whole film.
- Report a before/after table of the numbers, what the viewers now read, and what is still under the mark and why (small figures in a wide shot move few pixels).
