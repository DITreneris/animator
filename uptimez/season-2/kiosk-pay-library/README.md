# The kiosk payment library (22 Dec)

Tomas, 22 Dec: "for the library: spread the payment shots across season 2". Three Gemini sequences of one action
(Father pays Benny at the bagel kiosk, Mr. Vale behind him in the queue), 16 frames each, 1080 x 1920, our cast
in Gemini paint (season-2 hands come from Gemini, not code). Sources: Tomas's files `Don_NN`, `Benny_NN`, `Pay_NN`.

## The three angles

| Folder | Angle | Cast in frame | Fits the staging plan? |
|---|---|---|---|
| `3q/` (was `Don_`) | 3/4 from the street, the queue toward the lens | Father (Q1), Vale (Q2), Benny | yes: the queue left, Benny right, looks go right |
| `front/` (was `Benny_`) | front, medium, at the counter | Father, Vale, Benny | yes (= setup A, closer) |
| `top/` (was `Pay_`) | from above the counter | Father, Vale, Flora; Benny off frame | a neutral insert, not a main camera |

## Clips (frame ranges; play a clip, never across its reset)

| Folder | Clip | Frames | Note |
|---|---|---|---|
| 3q | rest, holding the bill | 01–04 | |
| 3q | reach and hand over | 05–11 | Benny takes it on 11 |
| 3q | Benny bags the money | 12–14 | |
| 3q | rest again | 15–16 | the bill is back in Father's hand: **14 → 15 is a reset**, cut there |
| front | peel a bill off the stack | 01–02 | |
| front | hand over | 03–11 | **09 and 10 are the same picture** (step 0.01) |
| front | Benny holds it, Father's hand empty | 13–16 | 16 → 01 resets the bill into Father's hand |
| top | peel a bill off the stack | 01–06 | |
| top | lay it on the counter | 07–12 | |
| top | let go, the bill stays | 13–16 | 16 → 01: the bill vanishes from the counter. **The bill lands in the caption zone** (y ~1700 of 1920): reframe before use |

Measured (266 px wide): neighbour steps 3q 0.2–1.5, front 0.4–0.9, top 0.8–4.1; only 2.6–10.6 % of the picture
ever changes, so each folder builds as one plate plus moving zones. Father's stack never gets thinner: if a clip
must loop, each cycle takes a NEW bill and the old one stays with Benny (nothing undone).

## Across season 2 (proposals; each goes through its episode's concept and grill)

Load rule: these are cutaways and establishing shots inside an A or B, never a thread of their own.

| Ep | Where | Clip | Why it is there |
|---|---|---|---|
| **E07** The Counter | "a thousand mentions, one person": the one real customer | front 03–16 | the counter climbs on Don's side while one man pays cash at a kiosk. **Conflict:** Vale stands behind him in every frame, so "one person" needs Vale out (one Gemini edit of the plate) |
| **E08** Don Sells #3 | Benny: "Nobody found me." | 3q 05–14 | he says it while taking Father's money: the customers are regulars, FIND found nobody; Don sells him Premium anyway (the dome on the case) |
| **E10–E11** R2 gossip; Sofía Sells #1 | the queue ahead of Sofía and Pam | top 01–16 (reframed) | shows who is ahead; Sofía and Pam talk behind Flora, out of this frame |
| **E14–E15** the kiosk TV: Ruby's show | Father in line, Ruby on the kiosk TV | front 01–02 + a new face (Father looking up) | Ruby melts for Father's money (D16, S6). Needs a Father face looking at the TV: not in these frames |
| **E18** the kiosk TV: the arrest (R6) | the queue frozen mid-payment | 3q 01–04 | everybody turns to the TV; one frame held |

Open: (1) whether Father pays with the club's **banded** cash, so the kiosk echoes S13 (one Gemini edit: a band on
the stack; check `secrets-ledger-v1.md` first); (2) the top shot's reframe; (3) Vale out for E07.

## Candidates (single frames, not yet in use) — `candidates/`

| File | Who | Fit | Before use |
|---|---|---|---|
| `back_client_sofia_pam.jpg` | the Client at the counter, Sofía, Pam (from behind, high) | **R2 gossip at the kiosk (E10–E11)**: Sofía and Pam in the queue behind the Client | Sofía (the blonde) out of her S2 look (order 18b); the Client's green jacket is his canon look, Pam is on model; the blue "7" card is a relic from an old episode (Tomas, 22 Dec): edit it out; Benny is missing |
| `back_father_vale_flora.jpg` | Father, Vale, Flora (from behind, high) | the same queue as the three paid sets | Benny is missing |

Both look the other way along the counter (the kiosk on the left, looks go up-left): they cannot be cut against
`3q/` or `front/` (the queue would jump sides; a mirror would flip BAGELS). Use alone, as an establishing shot.

## Round 2 (22 Dec, after orders 18a–18f)

| Folder / file | What | Measured | Verdict |
|---|---|---|---|
| `back_bagel/` (Tomas's `Benny_NN`) | from behind, high: Benny hands the Client a bagel; Sofía (S2 look) and Pam wait | steps 0.06–0.79, join 0.97, 1.8 % changes | **the cleanest set so far**: one plate + a hand zone. AI-4 / R2 |
| `back_wait/` (`Eile_NN`) | the same queue, the kiosk empty: the Client drums on the counter, Pam taps her foot | steps 0.7–3.2, join 0.68, 9.9 % (whole bodies boil) | closes; build as plate + three zones. The waiting before Benny comes back (AI-2: he is out back with the dome?) |
| `close/` (`pay_NN`) | close-up: Father counts and lays a bill on the counter, Vale behind | steps 3–11, join 10.5 (the bill vanishes) | the reset sits at 07→08 and 16→01; the bill lands at y ~1550–1750 of 1920, **under the captions** |
| `candidates/18b_…` | 18a + 18b: card gone, Sofía in her S2 look | — | OK; the Client's hand still up (not flat) |
| `candidates/18c_…` | + Benny | — | OK; became the first frame of `back_bagel/` |
| `candidates/18d_father_benny_alone.jpg` | Benny added, **but Vale and Flora removed** | — | not what was asked; useful as **E07 "one person"** |
| `candidates/18d_father_alone_no_benny.jpg` | Father alone, no Benny | — | an empty-kiosk variant |
| `candidates/18e_front_father_benny.jpg` | Vale removed, **Father's pose changed too** (points, 6.9 % of the frame) | — | a still, not a plate for `front/` |
| 18f (zoom-out) | not returned as asked (the close-up came instead) | — | still open |
| `front_solo/` (`Mokejimas_NN`) | front: Father alone pays Benny (no Vale) | see the reply of 22 Dec | **E07 "one person"**; the 18e still is its first frame |

## Pieces (Tomas, 22 Dec: "use them in small pieces, we have many angles")

Short clips cut between angles; each piece stays inside its own clean frames (no reset inside a piece).

| Piece | Folder | Frames | ~s at 12 fps | Job |
|---|---|---|---|---|
| P1 the street | EST `set_gemini/exterior/` | push 04 → 01 | 1.0 | where we are |
| P2 the count | `close/` | 01–07 | 0.6 | Father peels a bill (bill held high: clear of the captions until it lands) |
| P3 the hand-over | `front_solo/` | 01–08, 10–16 (09 = 08) | 1.3 | the bill goes to Benny |
| P4 the bag | `3q/` | 12–14 | 0.3 | Benny bags the money |
| P5 the queue waits | `back_wait/` | 01–16 | 1.3 | drumming, foot tapping |
| P6 the bagel | `back_bagel/` | 01–16 | 1.3 | Benny hands over the bagel |

**Cutting rule:** `3q/`, `front/`, `front_solo/` and `top/` share one screen direction (the queue left, Benny right);
`back_bagel/`, `back_wait/` and the two `candidates/back_*` look the other way. Never cut straight from one group to
the other: put the neutral `close/` (or the EST street) between them.

## back_wait_empty/ (22 Dec, order 19)
back_wait with an empty dome on the case (for K2 Coming Soon / AI-2). Gemini returned 16 identical frames
(`empty_dome_src/`, step 0.0), so only the dome is taken: one still patch pasted into a feathered mask
(x 23–166, y 448–606 at 1080) over each back_wait frame. Under the mask back_wait itself boiled 0.6–3.9, now still;
steps 0.7–3.4, join 0.8. The new dome has a dark wood stand; it reads empty at 270 px.

## client_grab/ (22 Dec, Tomas's Gemini set "Bagel_01–16")
Same back angle as back_wait (01 vs back_wait/01: 2.2). The Client lifts the dome (05–11), takes the premium bagel,
puts the dome back EMPTY (12–14) and holds the bagel low (15–16). Queue (Pam, Sofía) still: 0.15 %.
Steps 0.5–3.0, join 0.75 in pixels, but 16→01 puts the bagel back under the dome = a rewind: use once, end on 16.
Faults: 08 = 09 (step 0.02, drop 09); in 05–12 the coat is redrawn flat and the body grows (no shading, heavier
outline) — reads as a boil at 05 and back at 13. Ends where back_wait_empty starts (dome empty).

## client_eat/ (22 Dec, order 20b)
The Client chewing, eyes closed, medium close shot (face 42 % of the width, head at 16–43 % of the height, right edge
clear). Only the face changes (1.9 % of pixels, box x 295–741, y 332–805); hand, bagel, jacket and background are
pixel-still. But the chew is tiny: steps 0.16–0.42, join 0.17; the cheek and jaw barely move while every face line
shimmers a little, so at phone size it reads as a still that boils, not as chewing.

Kept on 22 Dec for the commit: client_eat/01 + swallowed (the 20b frames 02–16 were near-identical and unused),
empty_dome_src/01 (the 16 Gemini frames were identical); all new folders quantized like the rest.
