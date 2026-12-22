# First Search (episode 10): v39 plan — MUST + SHOULD

20 Dec. Plan only: nothing is built until Tomas says go. Built from three audits of **film v38** (`src/fs_film38.py`, `first-search/fs_film38_540.mp4`, 61.5 s, 49 shots) and checked against v38's own frames:

- **Audit E** (outside, English): "Soft Fail".
- **Audit L** (outside, Lithuanian): "OK su korekcijomis, 8/10", "DO NOT REDRAW. POLISH ONLY", target 52–55 s.
- **Audit C** (Claude, 20 Dec): frame-by-frame, one frame per shot plus checks.

Where an audit's claim did not match the frames, it is left out (see the end). Target length: **about 55 s**.

## How the work runs (rules this plan follows)

1. One branch: `first-search-v39`. The builder is `src/fs_film39.py`, a copy of `fs_film38.py` with asserted patches; `fs_film38.py` is kept.
2. Before any change, one line: "Keičiu: X. Visa kita lieka."
3. **Stills first:** the changed frames go out as .png (full size + 270 px, with the still checklist). **No render until Tomas says "tinka".**
4. Every gate must pass before a still is sent; gate counts are never the argument that a frame is good.
5. Two failed tries at the same spot: stop and show options with pictures.
6. Nothing already made is thrown out: trims of holds, timing and order only (except where a MUST says otherwise).
7. **Freeze rule:** rules written after the film (no name badges 17 Dec, the series bubble look 9 Dec) are not applied here unless Tomas picks them.
8. One render and one test round at the end, then commit (code and docs, no .mp4).

## Decisions needed from Tomas before building

| # | Question | Options |
|---|---|---|
| D1 | The last joke (M7) | **A.** The robot's screen "100% CUSTOMER SATISFACTION · CASE CLOSED" (his premise ending: "the robot emails the Client the 100% success report") · **B.** Robot line "Another successful customer interaction." |
| D2 | Start order | MUST 1–6 first (no decision needed), then M7 after D1 |

## MUST

| # | What | Where (v38) | Seen by | Rule / lesson | Fix | Done when |
|---|---|---|---|---|---|---|
| M1 | Things cut at the frame edge: the "Appro…" bubble and Don's face; Don's hand; the dark object bottom right; the robot at the left edge | f3 24.2 s; f1 20.2 s; "It found nothing." 17.5 s | C | Work order 4: nothing cut at the frame edge | Reframe the shots (camera, not moving people or props off the set); the "Approved." bubble whole and inside the safe area | Each shot's still at full size and 270 px: no bubble, face, hand or prop cut |
| M2 | "Young man." tail ends at Mom's hair, crosses the phone | youngman 33.0–34.6 s | C | Tails to the mouth (PR #62); speech gate | Tail to her mouth, not over the phone | speech_gate passes; still shown |
| M3 | Don's bump missing in the wide shot after the bonk, big in the next close-up | b 3.65–6.44 s | E (verified) | Continuity (running props: the bump) | The bump drawn in shot B at its scale | Still of B at full size and 270 px: bump visible |
| M4 | The blueprint strips do not match: narrow little strips in the flashback, wide vertical strips in Pam's hands | memory 46.7 s; show/plancu/fury 53.9–57.0 s | L (verified) | Canon first: one prop. Check episode 9 (`fs_ep9_shred.png`, the-onboarding v21) and One Star's taped plan before drawing | One strip width in both, taken from the canon; torn edges; Pam's fingers holding the paper, not laid on it (hands canon read first) | Prop sheet of the strips (thing, black silhouette, in the shot at full size and 270 px), approved before it goes into a shot |
| M5 | Mom's stretch stops the plot for 14.1 s | machines → eww, 25.7–39.8 s | E, L, C | Fix the essence first; nothing thrown out (E's "cut it all" is not taken) | Trim the holds; the thumb lick from 5 shots (round, lick, mouth, travel, scrub: 3.9 s) to 3 keeping the lick close-up and the scrub; target about 10–11 s for the stretch | Timing table before and after; the drawings unchanged |
| M6 | Friday / the shredder beat is too fast, and whose hand shreds is not shown | glance 0.5 s; memory 1.4 s (46.2–48.1 s) | E, L, C | Canon: in episode 9 Don puts the plan into the shredder ("We'll take care of it.", the-onboarding-film-v21.md) | Glance about 1.0 s with Don freezing; LAST WEEK about 2.0 s, and Don's sleeve and vest readable on the hand feeding it (from his rig, not a new hand) | Stills of glance and memory; the hand reads as Don's at 270 px |
| M7 | No final joke: "See you in court." → the exit → the heal | after fury, before heal (about 57–59 s) | E, L | The loop: the last frame still leads into frame 0 | Per D1 (A or B), placed after the door slam and before the heal close-up | Still of the new beat; the loop check (last frame vs frame 0) still passes |

## SHOULD

| # | What | Where (v38) | Seen by | Fix | Done when |
|---|---|---|---|---|---|
| S1 | Sofía's "Congrats Don!!" is on screen 0.5 s, so "That hussy." has no clear target | comments 30.4–30.9 s | E (target unclear), C (measured) | Her comment up earlier (about 1.2 s on screen) and the comments shot shortened overall (L: −1 to −2 s); the empty bottom half of the phone filled or cropped | Timing; still at 270 px |
| S2 | The full green zero holds only 0.3 s | wipe, green complete at 25.4 s, cut 25.7 s | C (measured) | Hold the full green about 0.8 s | Timing |
| S3 | The taped plan close-up is 0.9 s; bay 7's hole is episode 11's hand-off | plancu 54.7–55.6 s | C | About 1.6 s, the hole in bay 7 readable | Still at 270 px: bay 7 visible |
| S4 | Wide shots: characters small, empty sand-coloured space | 5, 35, 44, 49, 54 s | L, C | Characters 10–15% bigger in the main dialogue shots (camera, the set unchanged); a closer shot on emotional reactions | Composition check on each still: no quarter crowded and the rest empty, no one in the bottom dead zone |
| S5 | The small bubbles "It found nothing." and "Machines." are missed (E thought they had no bubbles) | 17.8 s, 25.7 s | E (misread), C | Bigger inside the film's own (old) bubble look; shorter tails | speech_gate; stills at 270 px |
| S6 | Sofía appears from nowhere in the opening: absent at 1.3 s, beside Don at 2.2 s, beside the Client at 3.0 s | open 0–3.0 s | C | She comes in (enters frame) in the wall shot; no new drawing of her | 10 fps strip of 0–3.6 s |
| S7 | Docs say v35: INDEX, README, STORYLINE row 10, `docs/sessions.md`; the v36/v37 builders carry v27's notes | — | C | `first-search-film-v39.md` (shot by shot, as v35's), the rows updated; v38 and v39 notes at the top of their builders | Links checked |
| S8 | No cold test since v32; v38's cold open never tested | — | C | Two fresh viewers, mute, frame grids, then direct questions (who shredded, whose comment, what the ending means) | Their misreads triaged in one round |

## Order

1. M1, M2, M3 (frame faults) → stills → "tinka"
2. M4 prop sheet → "tinka" → into the shots → stills
3. M5, M6 timing (and M6's hand) → timing table + stills → "tinka"
4. D1 → M7 → still → "tinka"
5. S1–S6 → stills → "tinka"
6. One render (540), speech check (`fs_film_qa.py`), loudness, loop check; S8 cold test; one round on its misreads
7. S7 docs; commit and push the branch (code and docs, no .mp4)

## Left out, and why

- **E: "cut the Mom subplot completely"**: work already made is kept and trimmed (M5).
- **E: "Sofía says *Machines.*"; "*It found nothing* has no bubble and only Don and the robot on screen"; "RESULTS stays red"**: the frames say otherwise (Mom at her desk with a bubble; Sofía in frame with a bubble; the wipe completes at 25.4 s). What is true is in S2 and S5.
- **E: rewrite "Friday, the bank." → "Bank meeting's Friday."**: a line change is Tomas's call; not in this plan.
- **E: a LinkedIn post as the ending**: it repeats episode 11 (the post and "Stupid human. 🤡").
- **E: re-voice the lines, pauses before the punchlines**: no gag is built on sound; sound is last (WANT).
- **L: Don's full five-step panic (sweat drop, blaming the robot)**: new acting, not polish (WANT); M6 takes its glance and freeze.
- **Name badges, the series bubble look**: freeze rule (WANT, Tomas's pick only).
